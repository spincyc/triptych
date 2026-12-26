"""One Settings sheet, one toolbar, and a remembered setup on both entrances."""

from __future__ import annotations

import re
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
PAGES = {
    "day.html": "day-reader.js", "day-reader.html": "day-reader.js",
    "index.html": "propers-reader.js", "propers-reader.html": "propers-reader.js",
}


def held(name: str) -> str:
    return (LITURGY / name).read_text(encoding="utf-8")


class ReaderSettingsTest(unittest.TestCase):
    def test_every_entrance_has_the_one_sheet_and_loads_it_in_order(self) -> None:
        for page, controller in PAGES.items():
            with self.subTest(page=page):
                html = held(page)
                sheet = re.findall(r"<dialog\b[^>]*\bdata-reader-settings\b[^>]*>(.*?)</dialog>", html, re.DOTALL)
                self.assertEqual(len(sheet), 1)
                self.assertIn("data-settings-body", sheet[0])
                self.assertIn("data-settings-close", sheet[0])
                # A shell surface would close on every render; this must not.
                self.assertNotIn("data-reader-surface", re.search(
                    r"<dialog\b[^>]*\bdata-reader-settings\b[^>]*>", html).group())
                scripts = re.findall(r'<script src="([^"]+)"', html)
                order = ["reader-preferences.js", controller, "reader-settings.js",
                         "reader-text-size.js", "reader-workspace.js"]
                self.assertEqual([name for name in scripts if name in order], order)
                self.assertEqual(html.count('href="reader-settings.css"'), 1)

    def test_both_entrances_use_the_same_plain_names(self) -> None:
        for page in PAGES:
            with self.subTest(page=page):
                html = held(page)
                for name, label in (("reader-orations", "Prayers"), ("reader-formulary", "Mass"),
                                    ("reader-witness", "English version")):
                    self.assertIn(f'<label for="{name}">{label}</label>', html)

    def test_controllers_save_at_the_change_and_not_at_the_render(self) -> None:
        for controller in ("day-reader.js", "propers-reader.js"):
            with self.subTest(controller=controller):
                source = held(controller)
                self.assertEqual(source.count("Preferences.rememberChange("), 1)
                self.assertIn("Contract.withRemembered(", source)
                self.assertNotIn("localStorage", source)
                self.assertNotIn("savePreferences", source)
        # The toolbar's own navigation saves too.
        self.assertIn("Preferences.rememberChange(", held("reader-workspace.js"))

    def test_links_between_the_entrances_have_one_builder(self) -> None:
        workspace = held("reader-workspace.js")
        self.assertNotRegex(workspace, r"href\s*=\s*'(?:day|index)\.html")
        self.assertIn("Preferences.linkTo(", workspace)
        self.assertNotIn("orations: state.languages.orations, mode: 'read'", held("day-reader.js"))

    def test_today_follows_the_date_steps(self) -> None:
        source = held("reader-workspace.js")
        self.assertIn("locusCluster.append(prevDayBtn, locusChip, nextDayBtn);", source)
        self.assertLess(source.index("leftAxis.appendChild(locusCluster)"),
                        source.index("leftAxis.appendChild(todayBtn)"))

    def test_a_closed_outline_does_no_work_and_renders_coalesce(self) -> None:
        source = held("reader-workspace.js")
        outline = source[source.index("function syncContentsWing()"):]
        self.assertLess(outline.index("ui.contentsOpen"), outline.index("spyObserver.disconnect()"))
        self.assertIn("if (!ui.contentsOpen || !outlineButtons.size) return;", source)
        # Only the frame scheduler and the install call run the sync directly.
        self.assertNotRegex(source, r"addEventListener\([^)]*, syncWorkspace\)")
        self.assertNotIn("MutationObserver(syncWorkspace)", source)

    def test_the_narrow_bar_never_scrolls_sideways(self) -> None:
        css = held("reader-workspace.css")
        bar = css[css.index(".ws-bar-inner {"):css.index("2. ")]
        self.assertNotIn("overflow-x", bar)
        self.assertNotIn("mask-image", bar)
        self.assertRegex(css, r"@media \(pointer: coarse\)[\s\S]*min-height: 44px")

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_setup_language_link_and_display_behaviour(self) -> None:
        for name in ("reader_preferences.mjs", "reader_text_size.mjs"):
            with self.subTest(name=name):
                result = subprocess.run(["node", "--test", str(ROOT / "tools/tests" / name)],
                                        cwd=ROOT, check=False, capture_output=True, text=True, timeout=60)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
