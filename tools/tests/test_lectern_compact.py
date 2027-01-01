"""Compact panes remain readable without changing the held text or its route."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import shutil
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
AVAILABLE = importlib.util.find_spec("textual") is not None and shutil.which("node")


@unittest.skipUnless(AVAILABLE, "Textual and node are required")
class CompactReaderTests(unittest.IsolatedAsyncioTestCase):
    async def settle(self, app, pilot):
        from lectern.snapshot import _settle
        await _settle(app, pilot)

    async def only_chrysostom(self, app, pilot):
        """Filter to one author: a lone author's group opens with the page."""
        owner = app.current()
        authors = {fragment["author"] for fragment in owner.current["chain"]["fragments"]}
        self.assertIn("John Chrysostom", authors)
        owner.hidden_authors = authors - {"John Chrysostom"}
        owner.load()
        await self.settle(app, pilot)

    async def test_propers_missal_names_fit_without_an_orphan_hotkey(self):
        from lectern.app import TriptychApp
        for width in (80, 120, 180):
            with self.subTest(width=width):
                app = TriptychApp(start="propers", intent={"calendar": "roman-1962"})
                async with app.run_test(size=(width, 40)) as pilot:
                    await self.settle(app, pilot)
                    self.assertEqual(app.query_one("#propers-missals").region.height, 1)
                    pills = str(app.query_one("#propers-missals").render())
                    self.assertIn("1962", pills)
                    self.assertIn("2008", pills)
                    self.assertIn("1920", pills)
                    self.assertNotIn("Postconciliar", pills)
                    await pilot.press("c")
                    await self.settle(app, pilot)
                    self.assertNotEqual(app.current().calendar, "roman-1962")

    async def test_catena_compact_reading_and_focus_survive_resize(self):
        from lectern.app import TriptychApp
        from lectern.surface import shown
        app = TriptychApp(start="catena", intent={"ref": "Phil 1"})
        async with app.run_test(size=(80, 30)) as pilot:
            await self.settle(app, pilot)
            owner = app.current()
            scripture = app.query_one("#catena-scripture")
            chain = app.query_one("#catena-chain")
            self.assertGreaterEqual(scripture.size.width, 70)
            self.assertGreaterEqual(chain.size.width, 70)
            self.assertGreaterEqual(chain.region.y, scripture.region.bottom)
            self.assertTrue(shown(app.query_one("#catena-instruction")))
            # The whole chapter has multiple authors. Open the second voice with the keyboard.
            listing = app.query_one("#catena-chain-list")
            self.assertEqual(owner.opened_groups, set())
            self.assertEqual(listing.highlighted_option.id, "grp-0")
            await pilot.press("down", "enter")
            await self.settle(app, pilot)
            groups = {1}
            self.assertEqual(owner.opened_groups, groups)
            self.assertFalse(shown(app.query_one("#catena-leads")))
            await pilot.press("L")
            await self.settle(app, pilot)
            self.assertTrue(shown(app.query_one("#catena-leads")))
            await pilot.press("L")
            await self.settle(app, pilot)
            self.assertFalse(shown(app.query_one("#catena-leads")))
            scripture.scroll_relative(y=3, animate=False)
            await pilot.pause()
            position = scripture.scroll_y
            await pilot.press("f")
            await self.settle(app, pilot)
            self.assertFalse(shown(app.query_one("#catena-strip-box")))
            self.assertEqual(scripture.scroll_y, position)
            for width in (120, 180, 80):
                await pilot.resize_terminal(width, 40 if width > 80 else 30)
                await self.settle(app, pilot)
                self.assertTrue(shown(app.focused))
                self.assertEqual(owner.opened_groups, groups)
                self.assertEqual(owner.current["reference"], "Philippians 1")
            await pilot.press("f")
            await self.settle(app, pilot)
            self.assertTrue(shown(app.query_one("#catena-strip-box")))
            # At 60x16, toggling f never collapses Scripture below min-height 4.
            await pilot.resize_terminal(60, 16)
            await self.settle(app, pilot)
            self.assertGreaterEqual(scripture.region.height, 4)
            await pilot.press("f")
            await self.settle(app, pilot)
            self.assertGreaterEqual(scripture.region.height, 4)

    async def test_catena_enter_walk_and_source_keep_the_selected_fragment(self):
        from lectern.app import TriptychApp
        from lectern.dialogs import Reading
        from lectern.surface import shown
        app = TriptychApp(start="catena", intent={"ref": "Phil 1:22"})
        async with app.run_test(size=(80, 30)) as pilot:
            await self.settle(app, pilot)
            await self.only_chrysostom(app, pilot)
            owner = app.current()
            first = owner.current["chain"]["fragments"][0]
            # A single author arrives at frag-0; Enter opens docked side-by-side reader.
            await pilot.press("enter")
            await self.settle(app, pilot)
            self.assertIs(app.screen, owner.screen)
            self.assertTrue(shown(app.query_one("#catena-reader")))
            self.assertTrue(shown(app.query_one("#catena-scripture")))
            body = owner._reader_text
            self.assertIn(first["id"], body)
            self.assertIn("Composition date not established", body)
            await pilot.press("n")
            await self.settle(app, pilot)
            self.assertTrue(shown(app.query_one("#catena-reader")))
            self.assertNotEqual(owner._reader_text, body)
            await pilot.press("p")
            await self.settle(app, pilot)
            self.assertEqual(owner._reader_text, body)
            # z zooms to fullscreen Reading modal, z returns to docked side-by-side.
            await pilot.press("z")
            await self.settle(app, pilot)
            self.assertIsInstance(app.screen, Reading)
            await pilot.press("z")
            await self.settle(app, pilot)
            self.assertIs(app.screen, owner.screen)
            await pilot.press("s")
            await self.settle(app, pilot)
            self.assertEqual(app.current().surface_id(), "sources")
            self.assertEqual(app.current().passage["id"], first["id"])

    async def test_cramped_catena_keeps_the_author_and_selected_fragment_visible(self):
        from lectern.app import TriptychApp
        from lectern.snapshot import _text
        from lectern.surface import shown

        app = TriptychApp(start="catena", intent={"ref": "Phil 1:22"})
        async with app.run_test(size=(80, 24)) as pilot:
            await self.settle(app, pilot)
            await self.only_chrysostom(app, pilot)
            owner = app.current()
            listing = app.query_one("#catena-chain-list")
            chain = app.query_one("#catena-chain")
            scripture = app.query_one("#catena-scripture")

            def visible_list():
                self.assertTrue(listing.has_focus)
                self.assertTrue(shown(listing))
                self.assertGreaterEqual(listing.region.height, min(3, listing.option_count))
                self.assertGreaterEqual(listing.region.y, chain.content_region.y)
                self.assertLessEqual(listing.region.bottom, chain.content_region.bottom)
                self.assertGreaterEqual(scripture.region.height, 4)

            visible_list()
            self.assertIn("John Chrysostom", _text(app, styles=False))
            self.assertEqual(listing.highlighted_option.id, "frag-0")
            extent = owner.current["chain"]["fragments"][0]["extent"]
            self.assertIn(extent, _text(app, styles=False))
            await pilot.press("enter")
            await self.settle(app, pilot)
            self.assertTrue(shown(app.query_one("#catena-reader")))
            self.assertTrue(shown(scripture))
            body = owner._reader_text
            self.assertIn(owner.current["chain"]["fragments"][0]["id"], body)
            await pilot.press("escape")
            await self.settle(app, pilot)
            for _ in range(2):
                await pilot.press("f")
                await self.settle(app, pilot)
                visible_list()
                self.assertEqual(listing.highlighted_option.id, "frag-0")
                self.assertIn(extent, _text(app, styles=False))
            for width, height in ((80, 30), (120, 40), (180, 40), (80, 24)):
                await pilot.resize_terminal(width, height)
                await self.settle(app, pilot)
                visible_list()
                self.assertEqual(listing.highlighted_option.id, "frag-0")
            await pilot.press("enter")
            await self.settle(app, pilot)
            self.assertEqual(owner._reader_text, body)


if __name__ == "__main__":
    unittest.main()
