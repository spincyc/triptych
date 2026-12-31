from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import unittest


import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
DAY = LITURGY / "reader-visual-reset-day.html"
PROPERS = LITURGY / "reader-visual-reset-propers.html"
CSS = LITURGY / "reader-visual-reset.css"
SCRIPT = LITURGY / "reader-visual-reset.js"
INSTRUMENT = LITURGY / "reader-instrument.css"
PRODUCTION_DAY = LITURGY / "day-reader.html"
PRODUCTION_PROPERS = LITURGY / "propers-reader.html"
BROWSER_HARNESS = ROOT / "tools/tests/liturgy_reader_visual_reset_browser.mjs"


def held(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def relative_luminance(color: str) -> float:
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        channel / 12.92
        if channel <= 0.04045
        else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(first: str, second: str) -> float:
    lighter, darker = sorted(
        (relative_luminance(first), relative_luminance(second)), reverse=True
    )
    return (lighter + 0.05) / (darker + 0.05)


def instrument_tokens(css: str) -> dict[str, str]:
    root = re.search(r":root\s*\{([^}]*)\}", css, re.DOTALL)
    if root is None:
        return {}
    return dict(
        re.findall(
            r"--([\w-]+):\s*(?:var\(--[\w-]+,\s*)?(#[0-9a-fA-F]{6})\)?\s*;",
            root.group(1),
        )
    )


class LiturgyReaderVisualResetTest(unittest.TestCase):
    def test_capture_matrix_uses_only_same_tree_prototype_and_production_pages(self) -> None:
        harness = held(BROWSER_HARNESS)
        self.assertNotIn("https://spincyc.github.io/triptych/liturgy/", harness)
        self.assertNotRegex(harness, r"before-(?:current|accepted)-")
        self.assertIn("variant: 'prototype'", harness)
        self.assertIn("variant: 'production'", harness)

    def test_prototypes_are_unlinked_noindex_pages(self) -> None:
        for path in (DAY, PROPERS):
            source = held(path)
            self.assertIn(
                '<meta name="robots" content="noindex, nofollow, noarchive, '
                'nosnippet, noimageindex">', source
            )
            self.assertIn("Unlinked visual-direction prototype · noindex", source)
        for public in (LITURGY / "day.html", LITURGY / "index.html"):
            self.assertNotIn("reader-visual-reset", held(public))

    def test_day_reuses_the_accepted_production_paths(self) -> None:
        scripts = re.findall(r'<script src="([^"]+)"></script>', held(DAY))
        self.assertEqual(
            scripts,
            [
                "../shared/browser-core.js",
                "assembly-model.js",
                "ordinary-seating.js",
                "day.js",
                "reader-state.js",
                # 2026-11-13: the missal-reader branch (2927f34b6e, dc9e7e97b3)
                # loads the reviewed sourced-conclusion and source-local actor
                # modules before the adapters on every reader route.
                "oration-conclusions.js",
                "source-local-actor-sequences.js",
                "reader-state-adapters.js",
                "source-choice-controls.js",
                "reader-shell.js",
                "day-study.js",
                "day-reader.js",
                "reader-visual-reset.js",
            ],
        )
        self.assertNotIn("renderProper", held(SCRIPT))
        self.assertNotIn("renderOrdinary", held(SCRIPT))
        self.assertNotIn("semantic seat", held(SCRIPT).lower())

    def test_propers_reuses_the_accepted_production_paths(self) -> None:
        scripts = re.findall(r'<script src="([^"]+)"></script>', held(PROPERS))
        self.assertEqual(
            scripts,
            [
                "../shared/browser-core.js",
                "ordinary-seating.js",
                "day.js",
                "reader-state.js",
                "oration-conclusions.js",
                "source-local-actor-sequences.js",
                "reader-state-adapters.js",
                "source-choice-controls.js",
                "reader-shell.js",
                "propers-events.js",
                "propers-reader.js",
                "reader-visual-reset.js",
            ],
        )
        source = held(PROPERS)
        self.assertEqual(source.count('data-mode="read"'), 1)
        self.assertNotIn('data-mode="missal"', source)
        self.assertIn(
            'document.querySelector(\'[data-mode="missal"]\')?.addEventListener',
            held(LITURGY / "propers-reader.js"),
        )
        self.assertNotIn("Study", source)
        self.assertNotIn("Compare", source)

    def test_three_directions_share_one_dom_and_component_layer(self) -> None:
        script = held(SCRIPT)
        css = held(CSS)
        self.assertIn("new Set(['folio', 'instrument', 'reader'])", script)
        for design in ("folio", "instrument", "reader"):
            self.assertIn(f'[data-design="{design}"]', css)
        for page in (DAY, PROPERS):
            source = held(page)
            self.assertEqual(source.count('data-reader-shell'), 1)
            self.assertIn('href="reader-visual-reset.css"', source)
            self.assertIn('src="reader-visual-reset.js"', source)

    def test_shared_shell_actions_have_local_svg_icons_and_text_names(self) -> None:
        script = held(SCRIPT)
        self.assertIn("createElementNS('http://www.w3.org/2000/svg'", script)
        self.assertNotIn("fetch(", script)
        for page in (DAY, PROPERS):
            source = held(page)
            actions = re.findall(
                r'<button[^>]+data-reader-action="([^"]+)"[^>]+data-icon="([^"]+)"[^>]*>(.*?)</button>',
                source,
                re.DOTALL,
            )
            self.assertEqual(len(actions), 4)
            for action, icon, body in actions:
                self.assertTrue(action)
                self.assertTrue(icon)
                self.assertRegex(body, r'class="action-label">[^<]+</span>')

    def test_instrument_finish_is_presentation_only_and_source_honest(self) -> None:
        script = held(SCRIPT)
        css = held(CSS)
        self.assertIn("normalizeInstrumentCoverage", script)
        self.assertIn("coverageNotice.replaceChildren(...uncompiled.childNodes)", script)
        self.assertIn("ordinary-absence-inline", script)
        self.assertNotIn("Some appointed text", script)
        self.assertIn('[data-design="instrument"] .reader-progress { display: none; }', css)
        self.assertIn('[data-design="instrument"] .ordinary-absence-inline', css)
        self.assertIn('border-left: 2px solid var(--vr-ink);', css)
        self.assertIn('background: var(--vr-panel);', css)

    def test_instrument_shell_has_continuous_edge_and_extreme_reflow_rules(self) -> None:
        css = held(CSS)
        self.assertIn('container: reader-shell / inline-size;', css)
        self.assertIn('@media (max-width: 71.999rem)', css)
        self.assertIn('@container reader-shell (max-width: 18rem)', css)
        self.assertIn('grid-template-columns: repeat(2, minmax(0, 1fr));', css)
        self.assertIn('white-space: nowrap;', css)
        instrument_edge = re.search(
            r'@media \(max-width: 71\.999rem\).*?'
            r'\.reader-visual-reset\[data-design="instrument"\] \.reader-actions \{(.*?)\n  \}',
            css,
            re.DOTALL,
        )
        self.assertIsNotNone(instrument_edge)
        rule = instrument_edge.group(1)
        self.assertIn('border-radius: 0;', rule)
        self.assertIn('background: var(--vr-panel);', rule)
        self.assertIn('box-shadow: none;', rule)

    def _assert_production_action_ownership(self, source: str, first_action: str) -> None:
        # Since f88c657866b6 (C5), Study is the fourth persistent command;
        # Details belongs to Mode. Count each owning surface, not page labels.
        docks = re.findall(r'<nav\b[^>]*class="reader-actions"[^>]*>(.*?)</nav>',
                           source, re.DOTALL)
        self.assertEqual(len(docks), 1)
        dock = docks[0]
        actions = re.findall(r'\bdata-reader-action="([^"]+)"', dock)
        self.assertEqual(actions, [first_action.lower(), "contents", "mode", "study"])
        self.assertEqual(re.findall(r'class="action-label">([^<]+)</span>', dock),
                         [first_action, "Contents", "Mode", "Study"])
        self.assertEqual(len(re.findall(r'<button\b', dock)), 4)
        modes = re.findall(r'<dialog\b[^>]*id="mode-surface"[^>]*>(.*?)</dialog>',
                           source, re.DOTALL)
        self.assertEqual(len(modes), 1)
        self.assertEqual(re.findall(r'\bdata-reader-action="([^"]+)"', modes[0]),
                         ["details"])
        self.assertEqual(re.findall(r'class="action-label">([^<]+)</span>', modes[0]),
                         ["Settings", "Details"])
        # Settings opens its own dialog; it is not a shell action.
        self.assertEqual(modes[0].count("data-reader-settings-open"), 1)
        self.assertEqual(len(re.findall(r"<dialog\b[^>]*\bdata-reader-settings\b", source)), 1)
        self.assertEqual(modes[0].count('data-mode="study"'), 1)
        self.assertEqual(re.findall(r'\bdata-reader-action="([^"]+)"', source),
                         [first_action.lower(), "contents", "mode", "study", "details"])

    def test_accepted_instrument_has_one_scoped_production_presentation_seam(self) -> None:
        css = held(INSTRUMENT)
        self.assertIn("Accepted Liturgical Instrument presentation", css)
        self.assertIn(".reader-instrument", css)
        self.assertIn("container: reader-shell / inline-size", css)
        self.assertIn('@container reader-shell (max-width: 18rem)', css)
        self.assertIn("ordinary-absence-inline", css)
        self.assertNotIn('[data-design=', css)
        for page, first_action in (
            (PRODUCTION_DAY, "Date"), (PRODUCTION_PROPERS, "Browse"),
            (LITURGY / "day.html", "Date"), (LITURGY / "index.html", "Browse"),
        ):
            source = held(page)
            self.assertIn('class="reader-shell reader-instrument"', source)
            self.assertIn('href="reader-instrument.css"', source)
            self.assertEqual(source.count('class="reader-masthead"'), 1)
            self._assert_production_action_ownership(source, first_action)
        self.assertIn("composeInstrumentAbsences", held(LITURGY / "day-reader.js"))
        self.assertIn("shellRoot.dataset.readerMode", held(LITURGY / "day-reader.js"))
        self.assertIn("coverageNotice.replaceChildren(...uncompiled.childNodes)", held(LITURGY / "propers-reader.js"))

    def test_instrument_response_safe_areas_and_print_reset_are_exact(self) -> None:
        css = held(INSTRUMENT)

        ordinary = read_json('structure/ordinary/postconciliar.json', ROOT)
        elements = [
            element
            for section in ordinary["sections"]
            for element in section["elements"]
        ]
        orate = next(
            element for element in elements
            if element["key"] == "praeparatio-donorum/orate-fratres"
        )
        latin = next(
            translation for translation in orate["translations"]
            if translation["lang"] == "la"
        )
        # Selected by speaker: since 2026-10-19 (C4) the Orate fratres turns
        # carry speakers only, because the 2002 Ordo n. 29 prints no versicle
        # or response mark, so no turn has a dialogue role to select by.
        responses = [
            turn for turn in latin["turns"]
            if turn.get("speaker") == "all"
        ]
        self.assertEqual(len(responses), 1)
        self.assertIsNone(responses[0]["dialogue_role"])
        self.assertRegex(responses[0]["text"], r"^R\.\s")
        # The printed `R.` is a reviewed, separated marker, so the common turn
        # representation sets one cue. No event-specific rule may hide a
        # generated cue on one dialogue again (removed 2026-10-19, C4).
        self.assertEqual(responses[0]["printed_marker"], "R.")
        self.assertNotIn("orate-fratres", css)
        self.assertIsNone(re.search(
            r'\[data-semantic-event-id="ordinary-element/[^"]*"\][^{]*'
            r'\.cue-mark::before',
            css,
        ))

        for rule in (
            "padding-inline: max(1rem, var(--reader-safe-left)) "
            "max(1rem, var(--reader-safe-right));",
            "padding-inline: max(1.5rem, var(--reader-safe-left)) "
            "max(1.5rem, var(--reader-safe-right));",
            "padding-inline: max(1.25rem, var(--reader-safe-left)) "
            "max(1.25rem, var(--reader-safe-right));",
        ):
            self.assertIn(rule, css)

        print_css = css[css.index("@media print"):]
        self.assertIn(
            ".reader-instrument .reader-document .ordinary-frame > "
            ".ordinary-element { display: block; }",
            print_css,
        )

    def test_instrument_contrast_and_dock_focus_are_explicit(self) -> None:
        css = held(INSTRUMENT)
        tokens = instrument_tokens(css)

        for background in (
            tokens["instrument-paper"],
            tokens["instrument-panel"],
            tokens["instrument-accent-soft"],
            "#ffffff",
        ):
            self.assertGreaterEqual(
                contrast_ratio(tokens["instrument-faint"], background),
                4.5,
                (tokens["instrument-faint"], background),
            )
        for background in (
            tokens["instrument-paper"],
            tokens["instrument-panel"],
            tokens["instrument-accent-soft"],
        ):
            self.assertGreaterEqual(
                contrast_ratio(tokens["instrument-control-line"], background),
                3.0,
                (tokens["instrument-control-line"], background),
            )

        form_controls = re.search(
            r"\.reader-instrument \.surface-field input,.*?"
            r"\.reader-instrument \.date-steps button\s*\{([^}]*)\}",
            css,
            re.DOTALL,
        )
        self.assertIsNotNone(form_controls)
        self.assertIn(
            "border: 1px solid var(--instrument-control-line);",
            form_controls.group(1),
        )
        dock_focus = re.search(
            r"\.reader-instrument \.reader-actions button:focus-visible\s*\{([^}]*)\}",
            css,
            re.DOTALL,
        )
        self.assertIsNotNone(dock_focus)
        self.assertRegex(dock_focus.group(1), r"outline-offset:\s*-[0-9.]+px")
        self.assertIn("--instrument-control-line: CanvasText;", css)

    def test_enlarged_surface_headings_keep_words_intact(self) -> None:
        css = held(INSTRUMENT)
        self.assertIn(
            "--instrument-control: clamp(44px, 3rem, 48px);",
            css,
        )
        heading = re.search(
            r"\.reader-instrument \.surface-head h2\s*\{([^}]*)\}",
            css,
            re.DOTALL,
        )
        self.assertIsNotNone(heading)
        self.assertIn("overflow-wrap: normal;", heading.group(1))
        self.assertIn("word-break: normal;", heading.group(1))
        self.assertIn(
            "padding-right: max(min(1.1rem, 20px), var(--reader-safe-right));",
            css,
        )
        self.assertIn(
            "padding-left: max(min(1.1rem, 20px), var(--reader-safe-left));",
            css,
        )

    def test_candidate_routes_have_static_privacy_and_route_neutral_identity(self) -> None:
        expected = {
            PRODUCTION_DAY: ("Day", "Date"),
            PRODUCTION_PROPERS: ("Propers", "Browse"),
        }
        robots = (
            '<meta name="robots" content="noindex, nofollow, noarchive, '
            'nosnippet, noimageindex">'
        )
        for path, (title, first_action) in expected.items():
            source = held(path)
            self.assertEqual(source.count(robots), 1, path.name)
            self.assertIn(f"<title>{title}</title>", source)
            self.assertNotIn('class="candidate-flag"', source)
            self.assertNotIn("internal candidate", source.lower())
            self._assert_production_action_ownership(source, first_action)
            for copy in (
                "The prayers and readings of the Mass.",
                "With notes on where each text comes from.",
            ):
                self.assertIn(copy, source)
            self.assertIn(
                "Two missals side by side." if path == PRODUCTION_DAY else
                # e28407c80 expanded Propers beyond oration-language pairs.
                "One Mass in two translations, Bibles, languages or readings.",
                source,
            )

    def test_compatibility_closure_uses_public_propers_state_and_day_owned_apparatus(self) -> None:
        state = held(LITURGY / "reader-state.js")
        propers = held(LITURGY / "propers-reader.js")
        proper_events = held(LITURGY / "propers-events.js")
        day = held(LITURGY / "day-reader.js")
        self.assertIn("'cycle', 'alternative', 'translation-witness'", state)
        self.assertIn("const PUBLIC_KEYS = Object.freeze", propers)
        self.assertIn("const LEGACY_KEYS = Object.freeze", propers)
        self.assertIn("publicKeys: PUBLIC_KEYS", propers)
        self.assertIn("legacyInputAliases: LEGACY_KEYS", propers)
        self.assertIn("publicKeys: PUBLIC_KEYS", propers)
        self.assertIn("const PUBLIC_KEYS = dependencies.publicKeys", proper_events)
        self.assertIn("row[PUBLIC_KEYS.cycle] = alternative.cycle", proper_events)
        self.assertIn("updates[PUBLIC_KEYS.translationWitness]", propers)
        self.assertIn("function reasoningApparatus(branch, rubrics)", day)
        self.assertIn("function commitResultDocument(row, assembled, state, showWhy)", day)
        self.assertIn("territorial-branch", day)
        self.assertNotIn("TriptychDayApparatus", day)

    def test_pages_have_unique_ids(self) -> None:
        for page in (DAY, PROPERS):
            ids = re.findall(r'\bid="([^"]+)"', held(page))
            self.assertEqual(len(ids), len(set(ids)), page.name)

    def test_visual_oracle_preserves_the_recorded_day_dependency_exception(self) -> None:
        expected = {
            "reader-visual-reset-day.html": "ff734f07b797e5706c7e62a4c890f47c32c0fbfd78bfc855f421a4123273c18d",
            "reader-visual-reset-propers.html": "e6f9afa33589068ba81585b15f288b154ad55e180f9ed2faa291e24cfc9c5ee3",
            "reader-visual-reset.css": "850e1acacb6f487a5c2f3118388b3fce7b96f9db667e783ba35cdef7d9918b48",
            "reader-visual-reset.js": "eb1c1dd5c0c9c7076b74f2187627dc56e39963429212c0a51872df0ea98a9679",
        }
        for name, digest in expected.items():
            source = (LITURGY / name).read_bytes()
            if name in {"reader-visual-reset-day.html", "reader-visual-reset-propers.html"}:
                # Only the newly authorized source-choice include is removed;
                # the original hashes and earlier Day Study exception stay put.
                dependency = b'<script src="source-choice-controls.js"></script>\n'
                self.assertEqual(source.count(dependency), 1, name)
                self.assertIn(dependency + b'<script src="reader-shell.js"></script>', source, name)
                source = source.replace(dependency, b"", 1)
                # 2026-11-13: the missal-reader branch (2927f34b6e, dc9e7e97b3)
                # added these two required adapter dependencies to both
                # prototypes. Subtract them, as above, so the original visual
                # bytes stay pinned; the script-order tests cover placement.
                dependency = (
                    b'<script src="oration-conclusions.js"></script>\n'
                    b'<script src="source-local-actor-sequences.js"></script>\n'
                )
                self.assertEqual(source.count(dependency), 1, name)
                self.assertIn(dependency + b'<script src="reader-state-adapters.js"></script>', source, name)
                source = source.replace(dependency, b"", 1)
            if name == "reader-visual-reset-day.html":
                # f88c657866b6 added this one required dependency; the bounded
                # exception is recorded in the roadmap at 033769e96e95.
                # Keep the original visual bytes pinned instead of blessing
                # the whole changed HTML. The script-order test covers placement.
                dependency = b'<script src="day-study.js"></script>\n'
                self.assertEqual(source.count(dependency), 1, name)
                source = source.replace(dependency, b"", 1)
            if name == "reader-visual-reset.css":
                # 2026-11-23 (2361a7d58e): the three font stacks became the
                # site's shared type roles. Put them back, so that the original
                # visual bytes stay pinned and only these lines may differ.
                for shared, original in (
                    (b"  --vr-serif: var(--serif);\n",
                     b'  --vr-serif: Charter, "Bitstream Charter", "Iowan Old Style", Baskerville, Georgia, serif;\n'),
                    (b"  --vr-sans: var(--sans);\n",
                     b'  --vr-sans: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;\n'),
                    (b"  --vr-mono: var(--mono);\n",
                     b"  --vr-mono: ui-monospace, SFMono-Regular, Consolas, monospace;\n"),
                ):
                    self.assertEqual(source.count(shared), 1, name)
                    source = source.replace(shared, original, 1)
            self.assertEqual(hashlib.sha256(source).hexdigest(), digest, name)


if __name__ == "__main__":
    unittest.main()
