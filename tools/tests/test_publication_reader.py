from __future__ import annotations

from pathlib import Path
import json
import tempfile
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import _publication_reader as reader


class PublicationReaderTest(unittest.TestCase):
    def setUp(self):
        self.records, self.products, self.routes, self.admitted = {}, {}, set(), set()

    def add(self, leaf, *, provider="gpt", roles=("canonical", "synthesis", "homily"), kind="proper-1962", title=None):
        owner = provider + "/" + leaf
        for role in roles:
            output = leaf if role == "canonical" else leaf + "-" + role
            key = (provider, output)
            self.records[key] = ({"id": owner, "kind": kind}, {"id": provider + "/" + output, "role": role})
            self.admitted.add(key)
            self.routes.add(f"web/{provider}/{output}.html")
            self.products[f"publication:{provider}/{output}"] = {"title": title or leaf.rsplit("/", 1)[-1]}
        return (provider, leaf)

    def contexts(self):
        return reader.contexts(self.records, self.admitted, self.products, self.routes)

    def test_companions_follow_declared_owner_roles_and_admission(self):
        key = self.add("propers/temporal/10-sunday")
        self.add("propers/temporal/11-sunday", roles=("canonical",))
        self.add("propers/temporal/12-sunday", provider="claude")
        self.add("propers/votive/10-mass")
        self.add("propers/temporal/13-document", kind="article")
        held = ("gpt", key[1] + "-homily")
        self.admitted.remove(held)
        contexts = self.contexts()
        self.assertNotIn(held, contexts)
        self.assertEqual([row["label"] for row in contexts[key]["outputs"]], ["Full Study Guide", "Synthesis"])
        self.assertEqual([row["owner"] for row in contexts[key]["choices"]],
                         ["gpt/propers/temporal/10-sunday", "gpt/propers/temporal/11-sunday"])

    def test_filename_similarity_does_not_create_companion(self):
        first = self.add("propers/temporal/a", roles=("canonical",))
        second = self.add("propers/temporal/a-homily", roles=("canonical",))
        contexts = self.contexts()
        self.assertEqual(len(contexts[first]["outputs"]), 1)
        self.assertEqual(contexts[second]["current"]["label"], "Full Study Guide")

    def test_adjacent_choice_preserves_treatment_and_names_fallback(self):
        self.add("propers/temporal/10-first")
        self.add("propers/temporal/11-second", roles=("canonical",))
        self.add("propers/temporal/12-third")
        current = self.contexts()[("gpt", "propers/temporal/10-first-homily")]
        self.assertTrue(current["choices"][1]["fallback"])
        self.assertEqual(current["choices"][2]["href"], "web/gpt/propers/temporal/12-third-homily.html")
        page = reader.wrap('<h2 id="opening">Opening</h2>', current, "web/gpt/propers/temporal/10-first-homily.html")
        self.assertIn('Next celebration — Full Study Guide', page)
        self.assertNotIn('rel="prev"', page)
        self.assertIn('rel="next"', page)

    def test_missing_route_is_not_offered_and_print_only_route_is_real(self):
        key = self.add("reference", roles=("canonical",), kind="reference")
        self.routes.clear()
        self.assertEqual(self.contexts(), {})
        self.routes.add("print/gpt/reference.html")
        self.assertEqual(self.contexts()[key]["current"]["href"], "print/gpt/reference.html")

    def test_source_owned_body_survives_byte_for_byte(self):
        key = self.add("propers/temporal/66-sunday")
        body = ('<section data-native-print="publication:gpt/example">'
                '<h1>Title</h1><h2 id="sec:appointed">Appointed <em>texts</em></h2>'
                '<p>Exact source &amp; qualification.</p><h3 id="note-one">Note</h3>'
                '<table><tr><td>Latin</td></tr></table>'
                '<script type="application/json" data-native-print-manifest>{"complete":true}</script></section>')
        page = reader.wrap(body, self.contexts()[key], "print/gpt/propers/temporal/66-sunday.html")
        self.assertEqual(page.count(body), 1)
        self.assertIn('href="#sec%3Aappointed">Appointed texts</a>', page)
        self.assertIn('href="#note-one">Note</a>', page)
        self.assertIn('href="../../../../web/gpt/propers/temporal/66-sunday-homily.html"', page)

    def test_anchor_collisions_and_unsafe_labels_do_not_change_existing_ids(self):
        key = self.add("work", title='Title <script> & "quoted"')
        self.add("work-other", title="Other")
        body = '<h2 id="reader-content">Text &lt;source&gt;</h2><p id="reader-content-2">A</p>'
        page = reader.wrap(body, self.contexts()[key], "web/gpt/work.html")
        self.assertIn('data-reader-content id="reader-content-3"', page)
        self.assertIn('href="#reader-content">Text &lt;source&gt;</a>', page)
        self.assertIn('Title &lt;script&gt; &amp; &quot;quoted&quot;', page)
        self.assertEqual(page.count(body), 1)

    def test_unanchored_heading_can_use_existing_section_boundary_without_mutation(self):
        key = self.add("work")
        body = '<section id="section-a"><h2>Section A</h2><p>Complete.</p></section>'
        page = reader.wrap(body, self.contexts()[key], "web/gpt/work.html")
        self.assertIn('href="#section-a">Section A</a>', page)
        self.assertIn(body, page)

    def test_empty_contents_have_an_existing_whole_document_target(self):
        key = self.add("work")
        page = reader.wrap('<h1>Title</h1><p>Body.</p>', self.contexts()[key], "web/gpt/work.html")
        self.assertIn('href="#reader-content">Document</a>', page)
        self.assertIn('id="reader-content"', page)

    def test_real_publisher_wraps_reader_and_print_routes_and_preserves_body(self):
        from .test_public_alpha import load_tool
        tool = load_tool()
        key = self.add("propers/temporal/66-sunday")
        body = '<article class="native-print-landing"><h2 id="body">Body</h2></article>'
        manifest = {"provider": "gpt", "providers": ["gpt", "claude"]}
        with mock.patch.object(tool, "load_manifest", return_value=manifest), \
                mock.patch.object(tool, "publication_reader_contexts", return_value=self.contexts()):
            for route in ("web/gpt/propers/temporal/66-sunday.html", "print/gpt/propers/temporal/66-sunday.html"):
                rendered, head, tail = tool.publication_reader_shell(body, route, "publication:gpt/propers/temporal/66-sunday")
                self.assertIn(body, rendered)
                self.assertIn('class="publication-reader"', rendered)
                self.assertIn("publication-reader.css", head)
                self.assertIn("publication-reader.js", tail)
                self.assertIn("catalogue-navigation.js", tail)
            self.assertEqual(tool.publication_reader_shell(body, "liturgy/day.html"), (body, "", ""))
            self.assertEqual(tool.publication_reader_shell(body, "print/bibles/clementine.html"), (body, "", ""))

    def test_held_reader_provider_gate_reuses_only_exact_current_manifest_text(self):
        from .test_public_alpha import load_tool
        tool = load_tool()
        self.add("work")
        contexts = self.contexts()
        article = "<article><h2 id='one'>One</h2></article>"
        route = "web/claude/work.html"
        def render():
            return tool.publication_reader_shell(article, route, "publication:gpt/work")

        with tempfile.TemporaryDirectory() as directory:
            tool.ROOT = Path(directory)
            tool.MANIFEST_PATH = tool.ROOT / "release.json"
            approved = json.dumps({"schema_version": 2, "provider": "gpt", "providers": ["gpt", "claude"]})
            tool.MANIFEST_PATH.write_text(approved)
            with mock.patch.object(tool, "publication_reader_contexts", return_value=contexts):
                cold = render()
                self.assertIn("publication-reader", cold[0])
                with mock.patch.object(tool, "_parse_manifest", wraps=tool._parse_manifest) as parse:
                    with tool.held_repository_inputs():
                        self.assertEqual(render(), cold)
                        self.assertEqual(render(), cold)
                        self.assertEqual(parse.call_count, 1)
                        tool.MANIFEST_PATH.write_text(approved.replace("claude", "scribe"))
                        self.assertEqual(render(), (article, "", ""))
                        tool.MANIFEST_PATH.write_text("{")
                        with self.assertRaisesRegex(tool.ReleaseError, "Cannot read release.json"):
                            render()
                        tool.MANIFEST_PATH.write_text(approved)
                        self.assertEqual(render(), cold)
                    with tool.held_repository_inputs():
                        self.assertEqual(render(), cold)
                    self.assertEqual(parse.call_count, 5)

    def test_legacy_catalogue_labels_use_declared_output_role(self):
        from .test_public_alpha import load_tool
        tool = load_tool()
        # Neither the old generic label nor the filename establishes a role:
        # the declaration does, whatever the catalogue source calls the link
        # (catalogue links name documents by declared role since 2026-11-16).
        key = ("gpt", "propers/temporal/66-companion")
        declaration = ({"id": "gpt/propers/temporal/66", "kind": "proper-1962"}, {"role": "homily"})
        with mock.patch.object(tool, "publication_source_records", return_value={key: declaration}), \
                mock.patch.object(tool, "source_to_output", return_value="66-companion.html"):
            self.assertEqual(tool.rewrite_links("library/test.md", "library/test.html",
                             "[PDF](../pdf/gpt/propers/temporal/66-companion.pdf)", {key}),
                             "[Homily](66-companion.html)")
            self.assertEqual(tool.rewrite_links("library/test.md", "library/test.html",
                             "[Synthesis](../pdf/gpt/propers/temporal/66-companion.pdf)", {key}),
                             "[Homily](66-companion.html)")

    def test_liturgical_series_ordering_and_prefix_trimming(self):
        # 1962 seasonal handbooks follow liturgical-year order, not A-Z.
        for slug in ("easter", "advent", "septuagesima", "christmas"):
            self.add(f"liturgy/roman-rite/1962/seasons/{slug}", provider="gemini",
                     roles=("canonical",), kind="seasonal-handbook-1962")
        # Postconciliar seasonal handbooks follow liturgical-year order.
        for slug in ("lent", "advent", "ordinary-time", "christmas-time"):
            self.add(f"liturgy/roman-rite/postconciliar/en-us/seasons/{slug}", provider="gpt",
                     roles=("canonical",), kind="seasonal-handbook-postconciliar")
        # Altar server guides group across kinds in catalog order.
        for slug, kind in (
            ("03-solemn-mass-cue-cards", "server-cards"),
            ("01-low-mass-flash-cards", "server-cards"),
            ("02-missa-cantata", "server-sung"),
            ("01-low-mass", "server-low-mass"),
            ("01-low-mass-trainer-manual", "server-trainer"),
        ):
            self.add(f"liturgy/roman-rite/1962/reference/altar-server-guides/{slug}",
                     roles=("canonical",), kind=kind)
        # Sanctuary pictorial dictionaries order comprehensive first and trim shared long prefix.
        prefix = "The Illustrated Dictionary of the Postconciliar Roman Sanctuary: "
        for slug, suffix in (
            ("sacristan", "Sacristan Edition"),
            ("altar-server", "Altar Server Edition"),
            ("comprehensive", "Comprehensive Edition"),
            ("general-reader", "General Reader Edition"),
        ):
            self.add(f"liturgy/roman-rite/postconciliar/2008-latin/reference/roman-sanctuary-dictionary/{slug}",
                     provider="gemini", roles=("canonical",),
                     kind="pictorial-dictionary-postconciliar", title=prefix + suffix)
        # Core & reference works group across ordinary/ and reference/ per rite.
        self.add("liturgy/roman-rite/1962/reference/liturgical-calendar", roles=("canonical",), kind="calendar-reference")
        self.add("liturgy/roman-rite/1962/ordinary/00-ordinary-of-the-mass", roles=("canonical",), kind="mass-ordinary")
        self.add("liturgy/roman-rite/1962/reference/assembling-the-mass", roles=("canonical",), kind="assembly-reference")
        self.add("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/reference/liturgical-calendar",
                 roles=("canonical",), kind="calendar-reference")
        self.add("liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/ordinary/00-order-of-mass",
                 roles=("canonical",), kind="mass-ordinary")

        ctxs = self.contexts()
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[("gemini", "liturgy/roman-rite/1962/seasons/advent")]["choices"]],
            ["advent", "christmas", "septuagesima", "easter"],
        )
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[("gpt", "liturgy/roman-rite/postconciliar/en-us/seasons/advent")]["choices"]],
            ["advent", "christmas-time", "ordinary-time", "lent"],
        )
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[("gpt", "liturgy/roman-rite/1962/reference/altar-server-guides/01-low-mass")]["choices"]],
            ["01-low-mass", "01-low-mass-trainer-manual", "01-low-mass-flash-cards", "02-missa-cantata", "03-solemn-mass-cue-cards"],
        )
        dict_ctx = ctxs[("gemini", "liturgy/roman-rite/postconciliar/2008-latin/reference/roman-sanctuary-dictionary/comprehensive")]
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in dict_ctx["choices"]],
            ["comprehensive", "altar-server", "sacristan", "general-reader"],
        )
        dict_page = reader.wrap('<h2 id="intro">Intro</h2>', dict_ctx,
                                "web/gemini/liturgy/roman-rite/postconciliar/2008-latin/reference/roman-sanctuary-dictionary/comprehensive.html")
        self.assertIn(f'title="{prefix}Comprehensive Edition" selected>Comprehensive Edition</option>', dict_page)
        self.assertIn(f'title="{prefix}Sacristan Edition">Sacristan Edition</option>', dict_page)
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[("gpt", "liturgy/roman-rite/1962/ordinary/00-ordinary-of-the-mass")]["choices"]],
            ["00-ordinary-of-the-mass", "assembling-the-mass", "liturgical-calendar"],
        )
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[("gpt", "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/ordinary/00-order-of-mass")]["choices"]],
            ["00-order-of-mass", "liturgical-calendar"],
        )

    def test_single_choice_single_output_and_thin_print_omit_redundant_chrome(self):
        solo = self.add("solo/doc", roles=("canonical",), kind="article")
        ctxs = self.contexts()
        web_page = reader.wrap('<h2 id="s1">One</h2>', ctxs[solo], "web/gpt/solo/doc.html")
        self.assertNotIn("data-reader-document-select", web_page)
        self.assertNotIn("publication-reader__treatments", web_page)
        self.assertIn("publication-reader__identity", web_page)
        self.assertIn("publication-reader__toc", web_page)
        self.assertIn("data-reader-progress", web_page)
        self.assertIn("data-reader-copy-link", web_page)

        print_page = reader.wrap('<article class="native-print-landing"><h1>Title</h1></article>',
                                 ctxs[solo], "print/gpt/solo/doc.html")
        self.assertNotIn("publication-reader__toc", print_page)
        self.assertNotIn("data-reader-progress", print_page)
        self.assertNotIn("data-reader-copy-link", print_page)
        self.assertNotIn("publication-reader__identity", print_page)
        self.assertNotIn("publication-reader__treatments", print_page)
        self.assertNotIn("publication-reader__toolbar", print_page)

        # Multi-output print page keeps Treatments nav but does not mark a web/ route aria-current="page".
        multi = self.add("propers/temporal/01-advent")
        multi_print = reader.wrap('<article class="native-print-landing"><h1>Advent</h1></article>',
                                  self.contexts()[multi], "print/gpt/propers/temporal/01-advent.html")
        self.assertIn("publication-reader__treatments", multi_print)
        self.assertNotIn('aria-current="page"', multi_print)
        self.assertNotIn("publication-reader__toc", multi_print)

    def test_long_handbook_toc_groups_subsections_under_chapter_disclosures(self):
        key = self.add("liturgy/roman-rite/1962/seasons/advent", roles=("canonical",), kind="seasonal-handbook-1962")
        parts = []
        for chapter in range(1, 11):
            parts.append(f'<h2 id="ch-{chapter}">Chapter {chapter}</h2>')
            for sub in range(1, 5):
                parts.append(f'<h3 id="ch-{chapter}-{sub}">Sub {chapter}.{sub}</h3>')
        page = reader.wrap("".join(parts), self.contexts()[key], "web/gpt/liturgy/roman-rite/1962/seasons/advent.html")
        self.assertIn('class="publication-reader__section-level-2 publication-reader__toc-chapter"', page)
        self.assertIn('<a data-reader-section href="#ch-1">Chapter 1</a>', page)
        self.assertIn('<details class="publication-reader__toc-group"><summary aria-label="Subsections of Chapter 1"></summary>', page)
        self.assertIn('href="#ch-10-4">Sub 10.4</a>', page)


if __name__ == "__main__":
    unittest.main()
