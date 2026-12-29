"""Structural and contract tests for Gemini 1962 and Postconciliar altar server guides."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _document_schema as schema  # noqa: E402
import _document_types as types  # noqa: E402
from document_schema_checks import liturgy  # noqa: E402

TLM_BASE = "liturgy/roman-rite/1962/reference/altar-server-guides"
PC_BASE = (
    "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english"
    "/reference/altar-server-guides"
)
PC_ES_BASE = (
    "liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish"
    "/reference/altar-server-guides"
)

GEMINI_LEAVES = {
    f"gemini/{TLM_BASE}/01-low-mass": ("server-low-mass", "server-booklet-v1"),
    f"gemini/{TLM_BASE}/01-low-mass-trainer-manual": ("server-trainer", "server-booklet-v1"),
    f"gemini/{TLM_BASE}/01-low-mass-flash-cards": ("server-cards", "server-flash-cards-v1"),
    f"gemini/{TLM_BASE}/02-missa-cantata": ("server-sung", "server-sung-guide-v1"),
    f"gemini/{TLM_BASE}/02-missa-cantata-cue-cards": ("server-cards", "server-cue-cards-v1"),
    f"gemini/{TLM_BASE}/03-solemn-mass": ("server-sung", "server-sung-guide-v1"),
    f"gemini/{TLM_BASE}/03-solemn-mass-cue-cards": ("server-cards", "server-cue-cards-v1"),
    f"gemini/{PC_BASE}/01-simple-mass": (
        "server-postconciliar-simple",
        "server-postconciliar-booklet-v1",
    ),
    f"gemini/{PC_BASE}/01-simple-mass-trainer-manual": (
        "server-postconciliar-trainer",
        "server-postconciliar-booklet-v1",
    ),
    f"gemini/{PC_BASE}/01-simple-mass-flash-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-flash-cards-v1",
    ),
    f"gemini/{PC_BASE}/02-sung-parish-mass": (
        "server-postconciliar-sung",
        "server-postconciliar-sung-guide-v1",
    ),
    f"gemini/{PC_BASE}/02-sung-parish-mass-cue-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-cue-cards-v1",
    ),
    f"gemini/{PC_BASE}/03-solemn-mass-with-deacon": (
        "server-postconciliar-sung",
        "server-postconciliar-sung-guide-v1",
    ),
    f"gemini/{PC_BASE}/03-solemn-mass-with-deacon-cue-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-cue-cards-v1",
    ),
    f"gemini/{PC_ES_BASE}/01-simple-mass": (
        "server-postconciliar-simple",
        "server-postconciliar-booklet-v1",
    ),
    f"gemini/{PC_ES_BASE}/01-simple-mass-trainer-manual": (
        "server-postconciliar-trainer",
        "server-postconciliar-booklet-v1",
    ),
    f"gemini/{PC_ES_BASE}/01-simple-mass-flash-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-flash-cards-v1",
    ),
    f"gemini/{PC_ES_BASE}/02-sung-parish-mass": (
        "server-postconciliar-sung",
        "server-postconciliar-sung-guide-v1",
    ),
    f"gemini/{PC_ES_BASE}/02-sung-parish-mass-cue-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-cue-cards-v1",
    ),
    f"gemini/{PC_ES_BASE}/03-solemn-mass-with-deacon": (
        "server-postconciliar-sung",
        "server-postconciliar-sung-guide-v1",
    ),
    f"gemini/{PC_ES_BASE}/03-solemn-mass-with-deacon-cue-cards": (
        "server-postconciliar-cards",
        "server-postconciliar-cue-cards-v1",
    ),
}


class GeminiAltarServerGuidesTests(unittest.TestCase):
    def test_postconciliar_document_types_are_registered(self):
        found = types.discover_types(ROOT)
        for type_id, expected_kinds in (
            ("server-postconciliar-booklet-v1",
             ("server-postconciliar-simple", "server-postconciliar-trainer")),
            ("server-postconciliar-flash-cards-v1", ("server-postconciliar-cards",)),
            ("server-postconciliar-sung-guide-v1", ("server-postconciliar-sung",)),
            ("server-postconciliar-cue-cards-v1", ("server-postconciliar-cards",)),
        ):
            with self.subTest(type_id=type_id):
                self.assertIn(type_id, found)
                self.assertEqual(found[type_id].kinds, expected_kinds)

    def test_all_fourteen_gemini_leaves_classify_and_have_current_entrypoints(self):
        found = types.discover_types(ROOT)
        for leaf_id, (expected_kind, expected_type) in GEMINI_LEAVES.items():
            with self.subTest(leaf=leaf_id):
                leaf_dir = ROOT / "src" / leaf_id
                self.assertEqual(schema.classify(ROOT, leaf_dir), expected_kind)
                decl = types.declaration(ROOT, leaf_dir, found)
                self.assertIsNotNone(decl)
                self.assertEqual(decl.type.id, expected_type)
                [result] = types.refresh(ROOT, [leaf_dir], check=True)
                self.assertEqual(
                    (result.changed, result.conflicts, result.orphans),
                    ((), (), ()),
                )

    def test_postconciliar_tex_contains_zero_prohibited_icel_triggers(self):
        for root_base in (PC_BASE, PC_ES_BASE):
            pc_root = ROOT / "src/gemini" / root_base
            for tex_path in sorted(pc_root.rglob("*.tex")):
                lowered = liturgy._text(tex_path).lower()
                for phrase in liturgy._POSTCONCILIAR_ICEL_TRIGGERS:
                    with self.subTest(file=tex_path.name, phrase=phrase):
                        self.assertNotIn(phrase, lowered)

    def test_card_companions_omit_reader_facing_alpha_status_text(self):
        for root_base in (TLM_BASE, PC_BASE, PC_ES_BASE):
            owner = ROOT / "src/gemini" / root_base
            for tex_path in sorted(owner.glob("shared/*action-cards.tex")):
                text = tex_path.read_text(encoding="utf-8")
                with self.subTest(file=tex_path.name):
                    self.assertNotIn("Alpha", text)
                    self.assertNotIn("Alfa", text)


if __name__ == "__main__":
    unittest.main()
