"""A catalog identity marker cannot replace a reader's publication link."""
from __future__ import annotations

import re
import unittest

from tools.tests import test_public_alpha as fixtures


class PublicationLinksTest(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = fixtures.PublicAlphaTest(methodName="runTest")
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.tool = self.fixture.tool

    def test_released_pdf_marker_cannot_replace_visible_link(self) -> None:
        for provider in ("gpt", "claude"):
            with self.subTest(provider=provider):
                if provider == "claude":
                    self.fixture.add_claude_publication("work", "release")
                marker = "work" if provider == "gpt" else "claude:work"
                other = "claude" if provider == "gpt" else "gpt"
                self.fixture.write(
                    "library/test.md",
                    (f"# Test\n<!-- triptych-publication-id: {marker} -->\n"
                     + (f"[Other edition](../pdf/{other}/work.pdf)\n"
                        if provider == "claude" else "")).encode(),
                )
                self.fixture.authorize_current_inputs()
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.validate_manifest(self.fixture.manifest)
                self.assertIn("expected one catalog link, found 0", str(failure.exception))

    def test_rendered_catalog_marker_cannot_replace_visible_link(self) -> None:
        self.fixture.write(
            "library/test.md", b"# Test\n<!-- triptych-publication-id: work -->\n"
        )
        self.fixture.write(
            "build/public-alpha/site/library/test.html",
            b"<h1>Test</h1><!-- triptych-publication-id: work -->",
        )
        errors = self.tool.verify_catalog_reachability(
            self.fixture.manifest,
            {("gpt", "work"): {"catalog": "library/test.md"}},
            self.fixture.root / "build/public-alpha/site",
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("publication is not reachable from library/test.html", errors[0])

    def test_commented_out_pdf_link_is_not_visible_catalog_ownership(self) -> None:
        for comment in ("<!-- [PDF](../pdf/gpt/work.pdf) -->",
                        "<!--\n[PDF](../pdf/gpt/work.pdf)\n-->"):
            with self.subTest(comment=comment):
                self.fixture.write("library/test.md", f"# Test\n{comment}\n".encode())
                self.fixture.authorize_current_inputs()
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.validate_manifest(self.fixture.manifest)
                self.assertIn("expected one catalog link, found 0", str(failure.exception))


class RepositoryPublicationLinksTest(unittest.TestCase):
    def test_every_released_edition_has_one_visible_link_in_its_own_catalog(self) -> None:
        """An edition with a PDF owns its PDF link, one without owns its Read link.

        Each language has its own library; another language's may point here as well.
        """
        tool, root = fixtures.load_tool(), fixtures.REPOSITORY_ROOT
        included = tool.included_publications(tool.publication_map(tool.load_manifest()), False)
        own = {kind: {} for kind in ("pdf", "web")}
        for prefix in ["", *(language.prefix for language in tool._site_chrome.prefixed_languages())]:
            for path in sorted((root / prefix / "library").glob("*.md")):
                catalog = path.relative_to(root).as_posix()
                language = tool._site_chrome.path_language(catalog).tag
                text = path.read_text(encoding="utf-8")
                # A row that only refers to an edition says so, and does not own it.
                rows = [line for line in text.splitlines() if "triptych-publication-reference:" not in line]
                # HTML comments establish ownership, never reader-visible links.
                visible = re.sub(r"<!--.*?-->", "", "\n".join(rows), flags=re.DOTALL)
                for kind, pattern in (("pdf", tool.PDF_LINK_RE), ("web", tool.WEB_LINK_RE)):
                    for identity in pattern.findall(visible):
                        if tool._site_languages.publication_language(identity[1]) == language:
                            own[kind].setdefault(identity, []).append(catalog)
        for identity, publication in included.items():
            with self.subTest(identity=identity):
                homes = own["pdf"].get(identity) or own["web"].get(identity)
                self.assertEqual(homes, [tool.publication_catalog(identity, publication)])

    def test_named_provider_columns_link_only_their_own_editions(self) -> None:
        for catalog in sorted((fixtures.REPOSITORY_ROOT / "library").glob("*.md")):
            providers = {}
            for number, line in enumerate(catalog.read_text(encoding="utf-8").splitlines(), 1):
                if not line.startswith("|"):
                    providers = {}
                    continue
                cells = line.strip("|").split("|")
                if any(cell.strip() in {"ChatGPT", "Claude", "Gemini"} for cell in cells):
                    providers = {i: {"ChatGPT": "gpt", "Claude": "claude", "Gemini": "gemini"}[cell.strip()]
                                 for i, cell in enumerate(cells)
                                 if cell.strip() in {"ChatGPT", "Claude", "Gemini"}}
                for index, provider in providers.items():
                    with self.subTest(catalog=catalog.name, line=number, provider=provider):
                        self.assertLess(index, len(cells))
                        for linked in re.findall(r"\.\./(?:pdf|web)/(gpt|claude|gemini)/", cells[index]):
                            self.assertEqual(linked, provider)


if __name__ == "__main__":
    unittest.main()
