"""Reader highlights, their mirrors and the history behind them."""
from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from tools.tests.test_public_alpha import load_tool

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _recent_changes as changes  # noqa: E402


class PublishedChangesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = load_tool()

    def test_home_links_and_language_switch_survive_rendering(self):
        site = self.site
        # Exercise the real HTML inventory without provisioning the Bible data.
        with mock.patch.object(site, "web_data_manifest_path", return_value=Path(__file__)), \
                mock.patch.object(site, "browser_products_declared", return_value=False):
            for prefix, other in (("", "es/"), ("es/", "../")):
                source = prefix + "CHANGES.md"
                route = prefix + "changes.html"
                self.assertEqual(site.PAGE_MAP[source], route)
                self.assertEqual(site.navigation_state(source), site.navigation_state(prefix + "README.md"))
                home = site.render_source_page(prefix + "README.md", prefix + "index.html", set(), False, {})
                self.assertIn('href="changes.html"', home)
                page = site.render_source_page(source, route, set(), False, {})
                self.assertIn(f'href="{other}changes.html"', page)
                self.assertNotIn("<!-- change:", page)
                body = page.split("<main ", 1)[1].split("</main>", 1)[0]
                self.assertIn('href="index.html"', body)
                self.assertEqual(body.count("<li>"), len(list(changes._entries(ROOT, source))))
                self.assertEqual(body.count("<li>"), body.count("<a ") - 1)

    def test_missing_route_cannot_silently_lose_its_link(self):
        with mock.patch.object(self.site, "source_to_output", return_value=None):
            with self.assertRaisesRegex(self.site.ReleaseError, "missing recent change destination"):
                self.site.rewrite_links("CHANGES.md", "changes.html", "[Read](missing.md)", set())

    def test_history_rejects_unknown_and_unrelated_commits(self):
        changes.validate(ROOT, self.site.PAGE_MAP)
        entry = next(changes._entries(ROOT, "CHANGES.md"))
        with self.assertRaisesRegex(ValueError, "did not change"):
            changes._evidence(ROOT, entry.commits[0], {"no-such-page.md"})
        with self.assertRaisesRegex(ValueError, "history"):
            changes._evidence(ROOT, "0" * 40, {"README.md"})


class EditorialRulesTest(unittest.TestCase):
    first, second = "a" * 40, "b" * 40
    note = f"- Read the [guide](guide.md#title). <!-- change: {first} -->"
    other = f"- Lean la [guía](guide.md#title). <!-- change: {first} -->"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "es").mkdir()
        self.pages = {"guide.md", "es/guide.md"}
        for name in self.pages:
            (self.root / name).touch()
        days = {self.first: date(2026, 12, 30), self.second: date(2026, 12, 31)}
        evidence = mock.patch.object(changes, "_evidence", side_effect=lambda root, sha, paths: days[sha])
        self.addCleanup(evidence.stop)
        evidence.start()

    def check(self, en, es):
        (self.root / "CHANGES.md").write_text("# News\n\n## December 30, 2026\n\n" + en)
        (self.root / "es/CHANGES.md").write_text("# Noticias\n\n## 30 de diciembre de 2026\n\n" + es)
        changes.validate(self.root, self.pages)

    def test_matched_notes_and_mismatches(self):
        self.check(self.note, self.other)
        for wrong in (self.other.replace("#title", "#later"), self.other.replace(self.first, self.second),
                      self.other + "\n" + self.other):
            with self.subTest(wrong=wrong), self.assertRaisesRegex(ValueError, "differs|same changes"):
                self.check(self.note, wrong)

    def test_invalid_notes(self):
        for wrong in (self.note.split(" <!--")[0], self.note.replace("Read", "x" * 160),
                      self.note.replace("Read", "Too long. Read"), self.note.replace("[", "!["),
                      self.note.replace("[", r"\["), self.note.replace("[", "`[").replace(")", ")`"),
                      self.note.replace("guide.md", "https://example.org/guide.md"),
                      self.note.replace("guide.md", "missing.md"), self.note.replace("Read", "[More](a)")):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                self.check(wrong, wrong)

    def test_spanish_uses_its_own_link_or_marks_an_english_fallback(self):
        fallback = self.other.replace("guide.md", "../guide.md")
        with self.assertRaisesRegex(ValueError, "Spanish destination"):
            self.check(self.note, fallback)
        (self.root / "es/guide.md").unlink()
        with self.assertRaisesRegex(ValueError, "Previsto"):
            self.check(self.note, fallback)
        self.check(self.note, fallback.replace("- ", "- Previsto · ", 1))

    def test_limit_and_reused_evidence(self):
        for n, error in ((2, "repeated"), (13, "at most 12")):
            with self.assertRaisesRegex(ValueError, error):
                self.check("\n".join([self.note] * n), "\n".join([self.other] * n))

    def test_newest_commit_dates_a_group_and_groups_run_newest_first(self):
        grouped = self.note.replace(self.first, self.first + " " + self.second)
        with self.assertRaisesRegex(ValueError, "December 31"):
            self.check(grouped, grouped)
        later = self.note.replace(self.first, self.second)
        with self.assertRaisesRegex(ValueError, "newest first"):
            self.check(self.note + "\n\n## December 31, 2026\n\n" + later,
                       self.other + "\n\n## 31 de diciembre de 2026\n\n" + later)
