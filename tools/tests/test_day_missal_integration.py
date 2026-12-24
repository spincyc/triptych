#!/usr/bin/env python3
"""Focused architecture, state, and isolation gates for Day Missal mode."""

from __future__ import annotations

import json
import subprocess
import tomllib
import unittest
from pathlib import Path


import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
HTML = LITURGY / "day-reader.html"
JS = LITURGY / "day-reader.js"
CSS = LITURGY / "day-reader.css"
PUBLIC_RENDERER = LITURGY / "day.js"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DayMissalIntegrationTests(unittest.TestCase):
    def test_day_details_keep_recension_boundaries_and_sources_visible(self) -> None:
        source = text(JS)
        for token in (
            "return runtime.structure && T.recensionContext(",
            "['Historical boundary — stands before', recension && recension.boundaryLabel]",
            "['Proper recension basis', recension && recension.coverageBasis]",
            "['Proper text source', recension && recension.textSource]",
            "['Inheritance basis', recension && recension.inheritanceBasis]",
        ):
            self.assertIn(token, source)

    def test_parts_asked_for_in_settings_stand_open_until_the_reader_closes_them(self) -> None:
        source = text(JS)
        self.assertIn("has: function (text) { return !closedFolds.has(text); }", source)
        self.assertIn("(statements += 1), folds,", source)
        # The undated Order asks nobody first, so its folds begin closed.
        self.assertIn("node.open = folds.has(group.text);", text(PUBLIC_RENDERER))

    def test_read_default_and_bounded_mode_surface(self) -> None:
        html = text(HTML)
        self.assertIn('data-mode="read"', html)
        self.assertIn('data-mode="missal"', html)
        self.assertNotIn('aria-disabled="true" disabled', html)
        self.assertIn('data-mode="study"', html)
        self.assertIn('data-mode="compare"', html)
        source = text(JS)
        self.assertIn("runtime.mode = normalized.state.requestedMode", source)
        self.assertIn("DayStudy.bindControls({", source)
        self.assertIn("input.navigate({ mode: mode, ordinary: mode === 'study' &&",
                      text(LITURGY / "day-study.js"))

    def test_one_production_renderer_and_one_seating_engine_own_the_frame(self) -> None:
        candidate = text(JS)
        public = text(PUBLIC_RENDERER)
        self.assertIn("let OrdinaryRenderer = window.TriptychOrdinaryRenderer", candidate)
        self.assertIn("await window.TriptychReaderOptionalRuntime?.forState(normalized.state)", candidate)
        self.assertIn("const frameEvents = (result.events || []).map", candidate)
        self.assertIn("event.kind === 'proper-choice'", candidate)
        self.assertIn("OrdinaryRenderer.renderSemanticFrame(frameEvents", candidate)
        self.assertIn("OrdinaryRenderer.renderElement(raw, ordinary, undefined,", candidate)
        self.assertIn("{ calendar: state.edition.id, formulary: mass && mass.key }", candidate)
        self.assertIn("T.renderProper", candidate)
        self.assertIn("window.TriptychOrdinaryRenderer", public)
        self.assertIn("renderSemanticFrame(massEvents(shown, placed)", public)
        self.assertNotIn("function seatPropers", candidate)
        self.assertNotIn("function massEvents", candidate)
        self.assertNotIn("innerHTML", candidate)

    def test_state_language_option_and_why_rules_are_explicit(self) -> None:
        source = text(JS)
        for token in (
            "validateExplicitVariants", "invalid-explicit-variant",
            "the explicit option is not applicable", "ordinary-lang",
            "function reasoningApparatus(branch, rubrics, structure, result, ordinary)",
            "appendProperReasoning(body, branch, rubrics, structure, result)",
            "appendOrdinaryReasoning(body, result, ordinary)",
            "Boolean(normalized.state.apparatus && normalized.state.apparatus.why)",
            "apparatus.className = 'day-reasoning'", "renderOrdinaryChoice",
            "window.OrdinarySeating.selectionMap", "group.options || []",
        ):
            self.assertIn(token, source)
        self.assertIn("DayStudy.attach(row)", source)
        self.assertIn("DayCompare.present({", source)
        self.assertNotIn("recognized.why === '1'", source)
        self.assertNotIn("recognized.rubrics === '1'", source)
        self.assertNotIn("group.options[0]", source)
        self.assertNotIn("Object.keys(group", source)
        self.assertNotIn(".sort()[0]", source)

    def test_real_edition_structures_remain_distinct_and_source_default_is_explicit(self) -> None:
        roman = json.loads((browser_data_root(ROOT) / 'structure/ordinary/roman-1962.json').read_text())
        post = json.loads((browser_data_root(ROOT) / 'structure/ordinary/postconciliar.json').read_text())
        roman_elements = sum(len(section["elements"]) for section in roman["sections"])
        post_elements = sum(len(section["elements"]) for section in post["sections"])
        # 2026-10-19 (C3): the Holy Spirit Preface's opening and the
        # Communicantes continuation are two more 1962 elements.
        # 2026-12-23: seven more rows of the 1861 book are excluded, and four
        # rubrics that only the Missal prints are shown. The sprinkling and the
        # prayers after Low Mass are two more sections; with the Communion of
        # the faithful they add 29 elements.
        self.assertEqual((len(roman["sections"]), roman_elements, len(roman["slots"])), (8, 231, 11))
        self.assertEqual(len(roman["exclusions"]), 19)
        self.assertEqual(
            {row["state"] for row in roman["exclusions"]},
            {"not-in-target-recension"},
        )
        self.assertEqual((len(post["sections"]), post_elements, len(post["slots"])), (7, 61, 12))  # C2 G5/G7, 2026-10-19
        self.assertEqual(roman.get("variants", []), [])
        groups = {row["group"]: row for row in post["variants"]}
        self.assertEqual(set(groups), {"penitential-act", "creed", "eucharistic-prayer"})
        self.assertEqual(
            [row["id"] for row in groups["eucharistic-prayer"]["options"]],
            ["ep-i", "ep-ii", "ep-iii", "ep-iv"],
        )
        self.assertEqual(
            [row["id"] for row in groups["eucharistic-prayer"]["options"] if row.get("default")],
            ["ep-i"],
        )

    def test_semantic_location_races_contents_and_details_have_owned_paths(self) -> None:
        candidate = text(JS)
        shell = text(LITURGY / "reader-shell.js")
        for token in (
            "captureModeLocation", "nearestProperLocation", "restorePendingNavigation",
            "modeStartedAt", "derivations", "if (!row || serial !== runtime.serial) return",
            "if (!rendered.length || serial !== runtime.serial) return",
            "renderContext", "sourceHooks", "data-semantic-location",
            "ordinary-option", "pendingNavigation", "committedRender",
            "(optionGroup || optionTarget).scrollIntoView({ block: 'start', behavior: 'auto' })",
        ):
            self.assertIn(token, candidate if token not in {"data-semantic-location"} else shell)
        self.assertIn("captureSemanticLocation", shell)
        self.assertIn("restoreSemanticLocation", shell)
        for branch_token in (
            "function locationPrefix(branch, multiple)",
            "function resultStateForBranch(state, branch, multiple)",
            "const territorial = /^territory\\/[^/]+\\//.exec(eventId)",
            "if (/^(?:proper|proper-choice)\\//.test(eventId)) return location",
            "runtime.branches.find(function (row) { return row.prefix === prefix; })",
            "id: (prefix || '') + event.id",
            "group.dataset.optionBranch === (held.focus.branch || '')",
        ):
            self.assertIn(branch_token, candidate)
        self.assertNotIn("JSON.stringify(runtime", candidate)
        self.assertNotIn("hook.kind + ': '", candidate)

    def test_every_outcome_has_one_deterministic_mode_commit_path(self) -> None:
        source = text(JS)
        self.assertIn("function commitOutcomePresentation(presentation)", source)
        self.assertIn("function requestedModeOf(parsed)", source)
        self.assertIn("mode ? modeLabel(mode) : 'Unavailable'", source)
        self.assertIn("outcomeClass: 'unrenderable'", source)
        self.assertIn("outcomeClass: hasUnresolved ? 'unresolved' : 'ready'", source)
        self.assertIn("function commitResultDocuments(rows, assembled, state, showWhy)", source)
        self.assertIn("function failedBranchDocument(branch, prefix, error)", source)
        self.assertIn("if (branchFailures === rendered.length)", source)
        self.assertIn("throw branchErrors[0]", source)
        self.assertIn("invalid: 'explicit state rejected'", source)
        self.assertNotIn("Read candidate limitation", source)

    def test_accessible_continuous_and_print_presentation_is_bounded(self) -> None:
        css = text(CSS)
        instrument = text(LITURGY / "reader-instrument.css")
        html = text(HTML)
        for token in (
            ".ordinary-choice", "min-height: 2.75rem", "overflow-x: clip",
            "@media (max-width: 25rem)", "@media print", ".ordinary-choice { display: none; }",
        ):
            self.assertIn(token, css)
        self.assertIn("role=\"radiogroup\"", html)
        self.assertIn("aria-live=\"polite\"", html)
        self.assertIn("day.css", html)
        self.assertIn("day-missal.css", html)
        self.assertIn('src="reader-optional-runtime.js"', html)
        self.assertNotIn('src="day.js"', html)
        self.assertIn("new URL('day.js', doc.currentScript.src)",
                      text(LITURGY / "reader-optional-runtime.js"))
        self.assertIn("ordinary-absence-inline", instrument)
        self.assertIn("composeInstrumentAbsences", text(JS))
        self.assertIn("shellRoot.dataset.readerMode", text(JS))

    def test_public_routes_renderer_and_test_fixtures_are_isolated(self) -> None:
        for relative in ("day.html", "index.html"):
            source = text(LITURGY / relative)
            self.assertIn("data-reader-shell", source)
            self.assertNotIn("reader-visual-reset", source)

        public_renderer = text(PUBLIC_RENDERER)
        self.assertIn("window.TriptychOrdinaryRenderer", public_renderer)
        self.assertIn("renderSemanticFrame", public_renderer)
        for path in (browser_data_root(ROOT)).rglob("*.json"):
            payload = text(path)
            self.assertNotIn("synthetic-cycle-order", payload, path.as_posix())
            self.assertNotIn("candidate-contract-only", payload, path.as_posix())

    def test_candidate_tracking_is_distinct_and_accepted(self) -> None:
        with (ROOT / "promised-deliverables.toml").open("rb") as handle:
            ledger = tomllib.load(handle)
        rows = [row for row in ledger["deliverables"] if row["id"] ==
                "liturgy-day-missal-w3-candidate-2026-08-05"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["state"], "complete")
        self.assertEqual(rows[0]["owner"], "src/web/browser/liturgy/day-reader.html")
        self.assertEqual(
            {requirement["status"] for requirement in rows[0]["requirements"]},
            {"pass"},
        )
        ids = [row["id"] for row in ledger["deliverables"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_javascript_syntax_and_browser_harness(self) -> None:
        for path in (JS, PUBLIC_RENDERER, LITURGY / "reader-shell.js"):
            subprocess.run(["node", "--check", str(path)], cwd=ROOT, check=True)
        subprocess.run(
            ["node", "--check", str(ROOT / "tools/tests/day_reader_integration_browser.mjs")],
            cwd=ROOT, check=True,
        )

    def test_browser_harness_waits_for_settled_scroll_target_and_focus(self) -> None:
        harness = text(ROOT / "tools/tests/day_reader_integration_browser.mjs")
        for token in (
            "async function waitForVisualSettlement",
            "requiredStableFrames: options.requiredStableFrames || 5",
            "requestAnimationFrame(resolve)",
            "targetIntersectsViewport",
            "activeElementIntersectsViewport",
            "Visual settlement timed out",
            "prefers-reduced-motion",
        ):
            self.assertIn(token, harness)
        self.assertNotIn("function postRenderFrames", harness)
        self.assertNotIn("setTimeout(resolve, 1000", harness)

    def test_browser_harness_covers_both_duplicate_ordinary_orderings(self) -> None:
        harness = text(ROOT / "tools/tests/day_reader_integration_browser.mjs")
        self.assertIn("STATES.roman + '&ordinary=0&ordinary=1'", harness)
        self.assertIn("STATES.roman + '&ordinary=1&ordinary=0'", harness)
        self.assertIn("both duplicated Ordinary orderings are neutral and history-independent", harness)
        self.assertIn("['Read', STATES.postconciliar]", harness)
        self.assertIn("['Missal', STATES.postMissal]", harness)


if __name__ == "__main__":
    unittest.main()
