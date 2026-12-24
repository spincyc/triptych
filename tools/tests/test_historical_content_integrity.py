"""Corpus-level honesty checks for the historical Missal states.

These checks intentionally derive their expectations from the current corpus.
Evidence-backed additions may fill a typed gap, add a recension departure, or
complete a Common without updating a hand-maintained count here. What may not
change silently is the meaning of a remaining gap, a reference, or inherited
text: absences stay visibly typed, references resolve to their source, and the
emitted pre-1955 structure retains its recension stamp and aggregate coverage.
"""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tomllib
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, data_file, read_json

ROOT = Path(__file__).resolve().parents[2]
CALENDARS = ROOT / "src" / "sources" / "calendars"
PROPER_STRUCTURES = browser_data_root(ROOT) / 'structure/propers'
ORDINARY_STRUCTURES = browser_data_root(ROOT) / 'structure/ordinary'
ORDINARY_INVENTORIES = ROOT / "src" / "sources" / "inventories"
HISTORICAL_CALENDARS = ("roman-1962", "roman-pre-1955")
ORDINARY_FRAME_APPLICABILITY = {"full", "none", "unavailable"}
PRE_1955_EXCEPTIONAL_ORDINARY_FRAMES = {
    "blessing-of-palms": "none",
    "blessing-of-ashes": "none",
    "vigil-of-pentecost-rites": "none",
    "blessing-of-candles": "none",
    "good-friday": "none",
}
PRE_1955_GENERATED_NONFULL_ORDINARY_FRAMES = {
    "advent-ember-wednesday": "unavailable",
    "lent-1-ember-wednesday": "unavailable",
    "lent-4-wednesday": "unavailable",
    "holy-wednesday": "unavailable",
    "pentecost-ember-wednesday": "unavailable",
    "september-ember-wednesday": "unavailable",
    **PRE_1955_EXCEPTIONAL_ORDINARY_FRAMES,
}
PRE_1955_EMBER_SATURDAYS = (
    "advent-ember-saturday",
    "lent-1-ember-saturday",
    "pentecost-ember-saturday",
    "september-ember-saturday",
)
POSTCONCILIAR_EXCEPTIONAL_ORDINARY_FRAMES = {
    "palm-sunday": "unavailable",
    "mass-of-the-lords-supper": "unavailable",
    "good-friday": "none",
    "easter-vigil": "unavailable",
}
ROMAN_1962_EXCEPTIONAL_ORDINARY_FRAMES = {
    "mass-of-the-lords-supper": "full",
    "blessing-of-candles": "none",
    "good-friday": "none",
    "easter-vigil": "full",
}
PLACEHOLDER_PROSE_PREFIX = "This entry is a placeholder"
HOLY_WEEK_READINGS = {
    "blessing-of-palms": ["Lesson", "Gospel"],
    "palm-sunday": ["Epistle", "Passion according to Matthew", "Passion according to Matthew (last part)"],
    "mass-of-the-lords-supper": ["Epistle", "Gospel", "Psalm at the Stripping of the Altars", "Gospel at the Mandatum"],
    "good-friday": ["First Lesson", "Second Lesson", "Passion according to John"],
    "easter-vigil": [
        f"{ordinal} Prophecy" for ordinal in (
            "First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh",
            "Eighth", "Ninth", "Tenth", "Eleventh", "Twelfth",
        )
    ] + ["Epistle", "Gospel"],
}
# These services are stated whole, with their chants and prayers.
HOLY_WEEK_WHOLE = {"palm-sunday", "blessing-of-palms", "mass-of-the-lords-supper", "good-friday", "easter-vigil"}
PRE_1955_WITNESS_GAP = (
    "artifact.catholic-church.missale-romanum.vatican-typica-1920."
    "missale-romanum-1920-text-aa646196"
)
ST_AUGUSTINE_KEY = "s-augustini-episcopi-confessoris-ecclesiae-doctoris"
ST_AUGUSTINE_PROPER_NAMES = [
    "Introit",
    "Collect",
    "Epistle",
    "Gradual",
    "Alleluia",
    "Gospel",
    "Offertory",
    "Secret",
    "Communion",
    "Postcommunion",
]
ST_AUGUSTINE_LATIN_ORATIONS = {
    "Collect": (
        "Adesto supplicationibus nostris, omnipotens Deus: et, quibus fiduciam\n"
        "sperandae pietatis indulges, intercedente beato Augustino Confessore tuo\n"
        "atque Pontifice, consuetae misericordiae tribue benignus effectum. Per\n"
        "Dominum nostrum."
    ),
    "Secret": (
        "Sancti Augustini Pontificis tui atque Doctoris nobis, Domine, pia non desit\n"
        "oratio: quae et munera nostra conciliet; et tuam nobis indulgentiam semper\n"
        "obtineat. Per Dominum nostrum Jesum Christum, Filium tuum: Qui tecum vivit\n"
        "et regnat in unitate."
    ),
    "Postcommunion": (
        "Ut nobis, Domine, tua sacrificia dent salutem: beatus Augustinus Pontifex\n"
        "tuus et Doctor egregius, quaesumus, precator accedat. Per Dominum nostrum."
    ),
}
ST_AUGUSTINE_ENGLISH_COLLECT = (
    # 2026-12-23: Lasance 1945, printed p. 1177. The 1861 book shortens the titles.
    "Give ear to our prayers, O almighty God, and, by the intercession of blessed "
    "Augustine, Thy confessor and bishop, graciously grant the effect of Thine "
    "accustomed mercy to those in whom Thou dost encourage a strong trust in the "
    "kindness which is their hope. Through our Lord."
)

sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402
import _missal_designators  # noqa: E402


def load_mass_propers():
    loader = SourceFileLoader(
        "historical_content_mass_propers", str(ROOT / "tools" / "mass-propers")
    )
    spec = spec_from_loader(loader.name, loader)
    assert spec is not None
    module = module_from_spec(spec)
    loader.exec_module(module)
    return module


def masses(document: dict):
    for section_name, body in (document.get("sections") or {}).items():
        if not isinstance(body, dict):
            continue
        for mass in body.get("masses") or []:
            if isinstance(mass, dict):
                yield section_name, body, mass


def direct_propers(mass: dict):
    for proper in mass.get("propers") or []:
        if isinstance(proper, dict):
            yield "", proper
    for form in mass.get("forms") or []:
        if not isinstance(form, dict):
            continue
        label = str(form.get("name") or "")
        for proper in form.get("propers") or []:
            if isinstance(proper, dict):
                yield label, proper


def reference_nodes(mass: dict):
    yield mass
    for _, proper in direct_propers(mass):
        yield proper


class HistoricalProperIntegrityTest(unittest.TestCase):
    def test_st_augustine_formulary_is_complete_in_both_historical_states(self):
        """The August 28 recovery reaches each historical source and public structure."""
        propers_tool = load_mass_propers()
        tokens = propers_tool.book_tokens()

        for calendar in HISTORICAL_CALENDARS:
            with self.subTest(calendar=calendar):
                document = _calendars.load_document(CALENDARS, calendar)
                mass = _calendars.mass_index(document)[ST_AUGUSTINE_KEY]
                appointed, problems = _calendars.resolve_propers(document, mass)
                self.assertEqual(problems, [])
                source_propers = [proper for _, proper, _ in appointed]
                self.assertEqual(
                    [str(proper["name"]) for proper in source_propers],
                    ST_AUGUSTINE_PROPER_NAMES,
                )
                source_by_name = {
                    str(proper["name"]): proper for proper in source_propers
                }
                self.assertEqual(
                    source_by_name["Gospel"]["verses"][0]["ref"],
                    "Matthew 5:13-19",
                )
                self.assertEqual(
                    source_by_name["Communion"]["verses"][0]["ref"],
                    "Luke 12:42",
                )
                for name, expected in ST_AUGUSTINE_LATIN_ORATIONS.items():
                    self.assertEqual(
                        str(source_by_name[name].get("text") or "").strip(),
                        expected,
                        (calendar, name),
                    )

                current = propers_tool.calendar_structure(CALENDARS, calendar, tokens)
                current_mass = next(
                    mass
                    for mass in current["masses"]
                    if mass["key"] == ST_AUGUSTINE_KEY
                )
                current_by_name = {
                    str(proper["name"]): proper
                    for proper in current_mass["propers"]
                }
                self.assertEqual(
                    list(current_by_name),
                    ST_AUGUSTINE_PROPER_NAMES,
                )
                if calendar == "roman-1962":
                    for name, expected in ST_AUGUSTINE_LATIN_ORATIONS.items():
                        self.assertEqual(
                            str(current_by_name[name].get("text") or "").strip(),
                            expected,
                            (calendar, name),
                        )
                else:
                    for name in ST_AUGUSTINE_LATIN_ORATIONS:
                        proper = current_by_name[name]
                        self.assertFalse(
                            str(proper.get("text") or "").strip(),
                            (calendar, name),
                        )
                        latin = proper.get("latin")
                        self.assertIsInstance(latin, dict, (calendar, name))
                        self.assertTrue(latin.get("withheld"), (calendar, name))
                        self.assertFalse(latin.get("held"), (calendar, name))
                        self.assertFalse(latin.get("available"), (calendar, name))
                        self.assertEqual(
                            latin.get("state"), "unavailable", (calendar, name)
                        )
                self.assertEqual(
                    [
                        str(translation["text"]).strip()
                        for translation in current_by_name["Collect"].get(
                            "translations"
                        )
                        or []
                        if translation.get("lang") == "en"
                    ],
                    [ST_AUGUSTINE_ENGLISH_COLLECT],
                )

                generated_path = data_file(f"structure/propers/{calendar}.json", ROOT)
                if generated_path.is_file():
                    generated = read_json(f"structure/propers/{calendar}.json", ROOT)
                    generated_mass = next(
                        mass
                        for mass in generated["masses"]
                        if mass["key"] == ST_AUGUSTINE_KEY
                    )
                    self.assertEqual(
                        generated_mass["propers"],
                        current_mass["propers"],
                        f"{generated_path} is stale",
                    )

    def test_1920_holy_week_serves_its_own_scripture_in_printed_order(self):
        raw = _calendars.load_document(CALENDARS, "roman-pre-1955", effective=False)
        source = _calendars.mass_index(raw)
        effective = _calendars.mass_index(_calendars.load_document(CALENDARS, "roman-pre-1955"))
        for key, roles in HOLY_WEEK_READINGS.items():
            with self.subTest(mass=key):
                mass = effective[key]
                readings = [proper for proper in mass["propers"] if proper["source"] == "scripture"]
                self.assertEqual([proper["name"] for proper in readings], roles)
                self.assertTrue(all(proper["verses"] for proper in readings))
                if key in HOLY_WEEK_WHOLE:
                    self.assertNotIn("text_status", source[key])
                    self.assertTrue(all(proper["text"].strip() for proper in mass["propers"]
                                        if proper not in readings))
                    continue
                self.assertEqual(source[key]["text_status"], {
                    "state": "partial", "scope": "missal-formulary",
                    "reasons": [{"kind": "witness-gap", "source_id": PRE_1955_WITNESS_GAP}],
                })
                self.assertEqual(mass["propers"], readings)
                self.assertIn(mass["ordinary_frame"]["applicability"], {"none", "unavailable"})
        passion = next(proper for proper in effective["palm-sunday"]["propers"]
                       if proper["name"] == "Passion according to Matthew")["verses"][0]
        self.assertEqual(passion["ranges"], [
            {"begin": {"chapter": 26, "verse": 1, "part": "b"},
             "end": {"chapter": 27, "verse": 61}}
        ])
        flood = next(proper for proper in effective["easter-vigil"]["propers"]
                     if proper["name"] == "Second Prophecy")["verses"][0]
        self.assertEqual(len(flood["ranges"]), 7)
        self.assertEqual(flood["ranges"][-1]["end"], {"chapter": 8, "verse": 21, "part": "a"})
        self.assertEqual(source["chrism-mass"]["departure"], "absent")
        self.assertNotIn("chrism-mass", effective)

    def test_holy_saturday_seats_its_rites_and_vespers_in_the_ordinary(self):
        """Each part but the four that every Mass has is seated by the day's own frame."""
        import tomllib
        source = tomllib.loads((ORDINARY_INVENTORIES / "roman-pre-1955-ordo-missae-v1.toml").read_text(encoding="utf-8"))
        frame = next(row for row in source["special_mass_frames"] if row["mass"] == "easter-vigil")
        seated = [name if isinstance(name, str) else name["name"] for seat in frame["seats"] for name in seat["propers"]]
        mass = _calendars.mass_index(_calendars.load_document(CALENDARS, "roman-pre-1955"))["easter-vigil"]
        names = [proper["name"] for proper in mass["propers"]]
        self.assertEqual(seated, [name for name in names if name not in {"Collect", "Epistle", "Gospel", "Secret"}])
        self.assertEqual(seated[-1], "Easter dismissal")
        self.assertNotIn("Postcommunion", names)

    def test_rogation_has_the_earlier_books_single_chant_between_the_readings(self):
        raw = _calendars.load_document(CALENDARS, "roman-pre-1955", effective=False)
        base = _calendars.load_document(CALENDARS, "roman-1962")
        document = _calendars._apply_departures(raw, base, "roman-1962")
        propers = _calendars.mass_index(document)["rogation-mass"]["propers"]
        epistle = next(i for i, row in enumerate(propers) if row["name"] == "Epistle")
        gospel = next(i for i, row in enumerate(propers) if row["name"] == "Gospel")
        self.assertEqual([(row["name"], row["verses"][0]["ref"]) for row in propers[epistle + 1:gospel]],
                         [("Alleluia", "Psalm 117:1")])
        self.assertIn("PDF 495–496", propers[epistle + 1]["notes"])
        for field, value in (("source_roles", ["Gradual", "Tract"]),
                             ("source_groups", ["rogation-post-epistle"]),
                             ("source_groups", ["missing-group"])):
            with self.subTest(field=field, value=value):
                changed = copy.deepcopy(raw)
                changed["replaced_chant_groups"][0][field] = value
                with self.assertRaisesRegex(ValueError, "complete foreign groups"):
                    _calendars._apply_departures(changed, base, "roman-1962")

    def test_the_older_book_has_no_shorter_ember_saturday(self):
        masses = _calendars.mass_index(_calendars.load_document(CALENDARS, "roman-pre-1955"))
        absent = {(key, form["id"]) for key, mass in masses.items() for form in mass.get("forms") or []
                  if form.get("absent_from_book")}
        self.assertEqual(absent, {(f"{season}-ember-saturday", "shorter")
                                  for season in ("advent", "lent-1", "pentecost", "september")})
        # No other Mass of the calendar withholds its Order on this ground.
        withheld = {(key, form.get("id", "main")) for key, mass in masses.items() for form in mass.get("forms") or [mass]
                    if (form.get("ordinary_frame") or {}).get("applicability") == "unavailable"}
        self.assertEqual(withheld, absent)
        later = _calendars.load_document(CALENDARS, "roman-1962")
        self.assertFalse(any(form.get("absent_from_book") for mass in _calendars.mass_index(later).values()
                             for form in mass.get("forms") or []))
        declared = {"basis": "why", "forms": [{"mass": "lent-1-monday", "form_id": "main", "proper": "Collect", "occurrence": 1}]}
        document = {**_calendars.load_document(CALENDARS, "roman-pre-1955"), "withheld_frames": declared}
        for change in ({"absent_from_book": True}, {"absent_from_book": False}, {"other": 1}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "withheld_frames"):
                _calendars._withhold_inherited_frames({**document, "withheld_frames": declared | change})

    def test_the_older_passions_begin_earlier_and_end_with_a_last_part(self):
        raw = _calendars.load_document(CALENDARS, "roman-pre-1955", effective=False)
        base = _calendars.load_document(CALENDARS, "roman-1962")
        document = _calendars.mass_index(_calendars._apply_departures(raw, base, "roman-1962"))
        for key, refs in (("palm-sunday", ["Matthew 26:1b-27:61", "Matthew 27:62-66"]),
                          ("holy-tuesday", ["Mark 14:1-15:41", "Mark 15:42-46"]),
                          ("holy-wednesday", ["Luke 22:1-23:49", "Luke 23:50-53"])):
            with self.subTest(mass=key):
                rows = [row for row in document[key]["propers"] if row["name"].startswith("Passion")]
                self.assertEqual([row["verses"][0]["ref"] for row in rows], refs)
                self.assertEqual(rows[1]["name"], rows[0]["name"] + " (last part)")
                self.assertIn("Bonn", rows[0]["notes"])
        # The 1962 readings stay as they are.
        later = _calendars.mass_index(base)["holy-tuesday"]["propers"]
        self.assertIn("Mark 14:32-72; 15:1-46", [row["verses"][0]["ref"] for row in later if row.get("verses")])
        for change in ({"source_proper": "Passion according to John"}, {"mass": "palm-sunday"}, {"basis": " "},
                       {"propers": []}, {"propers": [{"name": "Gospel", "source": "scripture", "verses": [{}]}]}):
            with self.subTest(change=change):
                changed = copy.deepcopy(raw)
                changed["replaced_passions"][0].update(change)
                with self.assertRaisesRegex(ValueError, "replaced_passions"):
                    _calendars._apply_departures(changed, base, "roman-1962")

    def test_january_octaves_and_epiphany_vigil_show_their_own_ordinary(self):
        subprocess.run(["node", str(ROOT / "tools/tests/roman_1920_january_ordinary.cjs"),
                        str(browser_data_root(ROOT))], check=True)

    def test_common_and_other_proper_references_resolve_in_both_states(self):
        """A Common is a source address, not a euphemism for missing material."""
        for calendar in HISTORICAL_CALENDARS:
            document = _calendars.load_document(CALENDARS, calendar)
            rows = list(masses(document))
            common_keys = {
                str(mass.get("key"))
                for section_name, body, mass in rows
                if body.get("kind") == "common" or section_name == "common"
            }
            self.assertTrue(common_keys, calendar)
            common_references = []
            for _, _, mass in rows:
                appointed, problems = _calendars.resolve_propers(document, mass)
                self.assertEqual(problems, [], (calendar, mass.get("key"), problems))
                for node in reference_nodes(mass):
                    reference = _calendars.reference_of(node)
                    if reference and str(reference.get("mass")) in common_keys:
                        common_references.append((mass, reference, appointed))

            self.assertTrue(common_references, calendar)
            for mass, reference, appointed in common_references:
                target = str(reference.get("mass"))
                self.assertTrue(appointed, (calendar, mass.get("key"), target))
                if node_name := reference.get("proper"):
                    # A named Common member can itself borrow a qualified
                    # member from another Common. The borrower must retain the
                    # terminal source identity rather than invent an immediate
                    # provenance for that intermediate wrapper.
                    target_mass = _calendars.mass_index(document)[target]
                    target_rows, trouble = _calendars.resolve_propers(document, target_mass)
                    self.assertEqual(trouble, [])
                    target_form = str(reference.get("form") or "")
                    selected = [(proper, provenance) for label, proper, provenance in target_rows
                                if proper.get("name") == node_name
                                and (not target_form or label == target_form)]
                    self.assertEqual(len(selected), 1, (target, node_name))
                    _, terminal = selected[0]
                    expected_origin = terminal or {"mass": target, "proper": node_name}
                    self.assertTrue(
                        any(
                            provenance
                            and provenance.get("mass") == expected_origin["mass"]
                            and provenance.get("proper") == expected_origin["proper"]
                            for _, _, provenance in appointed
                        ),
                        (calendar, mass.get("key"), target, node_name, expected_origin),
                    )

    def test_generated_pre_1955_output_preserves_gaps_and_provenance(self):
        """The served recension must not drop the facts that keep it provisional."""
        raw = _calendars.load_document(
            CALENDARS, "roman-pre-1955", effective=False
        )
        document = _calendars.load_document(CALENDARS, "roman-pre-1955")
        source_masses = _calendars.mass_index(document)
        generated = read_json("structure/propers/roman-pre-1955.json", ROOT)
        # Public context names the bounded witness without exposing its
        # protected source-study identity. All other coverage facts survive.
        expected_coverage = copy.deepcopy(raw["recension_coverage"])
        inheritance = expected_coverage["inheritance"]
        source = _missal_designators.calendar_identity(ROOT, inheritance["source_calendar"])
        self.assertIsNotNone(source)
        inheritance["source_edition"] = source["edition"]
        inheritance["source_edition_short"] = source["edition_short"]
        private_witness = (
            "edition.catholic-church.missale-romanum."
            "2004-bonn-palmarum-reimpressio-editio-28-iuxta-typicam-1920"
        )
        for evidence in expected_coverage["evidence"]:
            evidence["witnesses"] = [
                "Bonn 2004 reimpressio of a conformed edition of about 1954"
                if witness == private_witness else witness
                for witness in evidence["witnesses"]
            ]
        self.assertNotIn(private_witness, json.dumps(generated["recension_coverage"]))
        self.assertEqual(generated["recension_coverage"], expected_coverage)
        self.assertEqual(generated["advisory"], raw["advisory"])
        self.assertEqual(generated["stands_before"], raw["stands_before"])
        self.assertEqual(
            generated["stands_before"],
            ["de-rubricis-simpliciorem-1955", "maxima-redemptionis-1955"],
        )
        self.assertTrue(generated["advisory"].strip())
        generated_masses = {str(mass["key"]): mass for mass in generated["masses"]}
        self.assertEqual(set(generated_masses), set(source_masses))

        expected_placeholders = set()
        for key, mass in source_masses.items():
            stamp = mass.get("recension")
            self.assertIsInstance(stamp, dict, key)
            self.assertTrue(stamp.get("calendar"), key)
            if stamp.get("stated"):
                self.assertEqual(stamp.get("text_from"), "", key)
            else:
                self.assertEqual(stamp.get("text_from"), stamp.get("calendar"), key)
            if stamp.get("kind"):
                self.assertTrue(str(stamp.get("basis") or "").strip(), key)
            for additional in stamp.get("also") or []:
                self.assertTrue(additional.get("kind"), key)
                self.assertTrue(str(additional.get("basis") or "").strip(), key)

            appointed, problems = _calendars.resolve_propers(document, mass)
            self.assertEqual(problems, [], (key, problems))
            expected_placeholders.update(
                (key, form)
                for form, proper, _ in appointed
                if proper.get("name") == "Placeholder"
            )

            self.assertEqual(generated_masses[key].get("recension"), stamp, key)

        emitted_placeholders = [
            (str(mass["key"]), str(proper.get("form") or ""), proper)
            for mass in generated["masses"]
            for proper in mass.get("propers") or []
            if proper.get("name") == "Placeholder"
        ]
        self.assertEqual(
            {(key, form) for key, form, _ in emitted_placeholders},
            expected_placeholders,
        )
        for key, form, proper in emitted_placeholders:
            self.assertFalse(str(proper.get("text") or "").strip(), (key, form))

    def test_non_recension_structures_do_not_invent_recension_coverage(self):
        for calendar in ("roman-1962", "postconciliar"):
            with self.subTest(calendar=calendar):
                payload = read_json(f"structure/propers/{calendar}.json", ROOT)
                self.assertNotIn("recension_coverage", payload)
                self.assertNotIn("advisory", payload)
                self.assertNotIn("stands_before", payload)

    def test_generated_historical_propers_do_not_emit_placeholder_prose(self):
        """Repository status prose is never emitted as appointed liturgical text."""
        sentinel_texts = set()
        for calendar in HISTORICAL_CALENDARS:
            document = _calendars.load_document(CALENDARS, calendar, effective=False)
            for _, _, mass in masses(document):
                for _, proper in direct_propers(mass):
                    text = str(proper.get("text") or "").strip()
                    if proper.get("name") == "Placeholder" or text.startswith(
                        PLACEHOLDER_PROSE_PREFIX
                    ):
                        self.assertTrue(text, (calendar, mass.get("key")))
                        sentinel_texts.add(text)

        for calendar in HISTORICAL_CALENDARS:
            payload = read_json(f"structure/propers/{calendar}.json", ROOT)
            for mass in payload["masses"]:
                for proper in mass.get("propers") or []:
                    self.assertNotEqual(
                        proper.get("name"),
                        "Placeholder",
                        (calendar, mass.get("key")),
                    )
                    text = str(proper.get("text") or "").strip()
                    self.assertNotIn(
                        text,
                        sentinel_texts,
                        (calendar, mass.get("key"), proper.get("name")),
                    )


class Pre1955OrdinaryFrameIntegrityTest(unittest.TestCase):
    def test_exceptional_rites_state_ordinary_frame_applicability(self):
        """Non-Mass and uncollated rites may not inherit a full Mass frame."""
        document = _calendars.load_document(
            CALENDARS, "roman-pre-1955", effective=False
        )
        source_masses = _calendars.mass_index(document)

        for key, expected in PRE_1955_EXCEPTIONAL_ORDINARY_FRAMES.items():
            self.assertIn(key, source_masses)
            frame = source_masses[key].get("ordinary_frame")
            self.assertIsInstance(frame, dict, key)
            self.assertEqual(frame.get("applicability"), expected, key)
            self.assertTrue(str(frame.get("basis") or "").strip(), key)

        for key, mass in source_masses.items():
            frame = mass.get("ordinary_frame")
            if frame is None:
                continue
            self.assertIsInstance(frame, dict, key)
            self.assertIn(frame.get("applicability"), ORDINARY_FRAME_APPLICABILITY, key)
            self.assertTrue(str(frame.get("basis") or "").strip(), key)

    def test_generated_structures_omit_default_frames_and_preserve_exceptions(self):
        """Only source-declared mappings cross the browser serialization boundary."""
        propers = load_mass_propers()
        tokens = propers.book_tokens()
        for calendar in ("postconciliar", *HISTORICAL_CALENDARS):
            with self.subTest(calendar=calendar):
                source = _calendars.load_document(CALENDARS, calendar)
                expected = {
                    key: mass["ordinary_frame"]
                    for key, mass in _calendars.mass_index(source).items()
                    if isinstance(mass.get("ordinary_frame"), dict)
                }
                generated = propers.calendar_structure(CALENDARS, calendar, tokens)
                emitted = {
                    str(mass["key"]): mass["ordinary_frame"]
                    for mass in generated["masses"]
                    if "ordinary_frame" in mass
                }

                self.assertEqual(emitted, expected)
                source_forms = {
                    (mass["key"], form["id"]): form["ordinary_frame"]
                    for mass in _calendars.mass_index(source).values()
                    for form in mass.get("forms", [])
                    if "ordinary_frame" in form
                }
                emitted_forms = {
                    (mass["key"], form["id"]): form["ordinary_frame"]
                    for mass in generated["masses"]
                    for form in mass.get("forms", [])
                    if "ordinary_frame" in form
                }
                self.assertEqual(emitted_forms, source_forms)
                if calendar == "roman-pre-1955":
                    for key in PRE_1955_EMBER_SATURDAYS:
                        self.assertNotIn(key, emitted)
                        for form_id in ("longer", "shorter"):
                            frame = emitted_forms[key, form_id]
                            self.assertEqual(frame["applicability"], "unavailable")
                            self.assertTrue(frame["basis"].strip())
                for key, frame in emitted.items():
                    self.assertIn(frame.get("applicability"), ORDINARY_FRAME_APPLICABILITY, key)
                    self.assertTrue(str(frame.get("basis") or "").strip(), key)
                self.assertTrue(
                    all(isinstance(frame, dict) for frame in emitted.values())
                )
                expected_applicability = {
                    "postconciliar": POSTCONCILIAR_EXCEPTIONAL_ORDINARY_FRAMES,
                    "roman-1962": ROMAN_1962_EXCEPTIONAL_ORDINARY_FRAMES,
                    "roman-pre-1955": PRE_1955_GENERATED_NONFULL_ORDINARY_FRAMES,
                }[calendar]
                emitted_applicability = {
                    key: frame["applicability"] for key, frame in emitted.items()
                }
                # New source-backed exceptions may be added. Preserve every
                # independently specified exceptional rite and require all
                # emitted rows, including additions, to match the source above.
                self.assertLessEqual(expected_applicability.items(), emitted_applicability.items())
                if calendar == "roman-1962":
                    held = tomllib.loads((ORDINARY_INVENTORIES / "roman-1962-ordo-missae-v1.toml").read_text())
                    self.assertEqual({key for key, value in emitted_applicability.items() if value == "full"},
                                     {frame["mass"] for frame in held["special_mass_frames"]})
                else:
                    self.assertNotIn("full", emitted_applicability.values())


class HistoricalOrdinaryIntegrityTest(unittest.TestCase):
    def test_every_unheld_historical_ordinary_side_names_a_typed_absence(self):
        """No empty translation cell may be mistaken for a liturgical omission."""
        for calendar in HISTORICAL_CALENDARS:
            payload = json.loads(
                (ORDINARY_STRUCTURES / f"{calendar}.json").read_text(encoding="utf-8")
            )
            source = tomllib.loads(
                (ORDINARY_INVENTORIES / f"{calendar}-ordo-missae-v1.toml").read_text(
                    encoding="utf-8"
                )
            )
            source_absences = {
                str(row["key"]): row for row in source.get("absences") or []
            }
            absence_rows = {str(row["key"]): row for row in payload["absences"]}
            language_sides = {"en": "english", "la": "latin"}
            references = {key: 0 for key in absence_rows}

            for section in payload["sections"]:
                for element in section["elements"]:
                    held = {str(row["lang"]) for row in element.get("translations") or []}
                    for language in payload["languages"]:
                        lang = str(language["lang"])
                        context = (calendar, element["key"], lang)
                        reason = (element.get("absent") or {}).get(language_sides[lang])
                        self.assertNotEqual(lang in held, bool(reason), context)
                        if reason:
                            self.assertIn(reason, absence_rows, context)
                            self.assertTrue(absence_rows[reason].get("kind"), (calendar, reason))
                            self.assertEqual(
                                set(absence_rows[reason]),
                                {"key", "label", "count", "state", "kind"},
                                (calendar, reason),
                            )
                            self.assertTrue(str(absence_rows[reason]["label"]).strip())
                            self.assertIn(reason, source_absences, (calendar, reason))
                            self.assertTrue(
                                str(source_absences[reason].get("what") or "").strip(),
                                (calendar, reason),
                            )
                            references[reason] += 1

            self.assertEqual(
                references,
                {key: int(row["count"]) for key, row in absence_rows.items()},
                calendar,
            )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
