"""Corpus-level truthfulness checks for the postconciliar Missal state.

The postconciliar index is intentionally incomplete.  These checks do not turn
that fact into an invented completeness target: they hold the distinction
between text the project has, a Missal heading that points to a Common, and a
formulary whose structure has not yet been established from an admissible
witness.  Evidence-backed work may fill any gap without changing a count here;
what may not return is pseudo-text named ``Placeholder`` where the source
already supports a typed structural absence.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
from collections import Counter
import sys
import tomllib
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]
CALENDARS = ROOT / "src" / "sources" / "calendars"
PLACEHOLDER_TEXT = (
    "This entry is a placeholder pending formula migration and source verification."
)
COMMON_POINTER_SOURCE = (
    "artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary."
    "antiphonary-pdf"
)
COMMON_REFERRAL_FORMULARY_STATUS = {
    "state": "partial",
    "scope": "missal-formulary",
    "reasons": [{
        "kind": "witness-gap",
        "source_id": (
            "edition.catholic-church.missale-romanum."
            "vatican-typica-tertia-reimpressio-emendata-2008"
        ),
    }],
}
COMMON_HEADING_MASSES = {
    "our-lady-fatima",
    "our-lady-guadalupe",
    "saint-adalbert-bishop-martyr",
    "saint-catherine-alexandria-virgin-martyr",
    "saint-juan-diego-cuauhtlatoatzin",
    "saint-josephine-bakhita-virgin",
    "saint-louis-grignion-montfort-priest",
    "saint-peter-julian-eymard-priest",
    "saint-pius-pietrelcina-priest",
    "saint-rita-cascia-religious",
    "saint-sharbel-makhluf-priest",
    "saint-teresa-benedicta-cross-virgin-martyr",
    "saints-lawrence-ruiz-companions-martyrs",
    "saints-augustine-zhao-rong-priest-companions",
    "saints-christopher-magallanes-priest-companions-martyrs",
}
TRACKED_EVIDENCE = re.compile(
    r"src/sources/inventories/[A-Za-z0-9][A-Za-z0-9._-]*\.(?:md|toml)"
)
ORDINARY_INVENTORY = (
    ROOT / "src" / "sources" / "inventories" / "postconciliar-ordo-missae-v1.toml"
)
TRANSLATION_INVENTORY = (
    ROOT
    / "src"
    / "sources"
    / "inventories"
    / "postconciliar-proper-translations-v1.toml"
)
SANCTORAL_INVENTORY = (
    ROOT
    / "src"
    / "sources"
    / "inventories"
    / "postconciliar-sanctoral-acquisition-v1.toml"
)
LENT_WEEKDAY_PASSAGE = (
    ROOT
    / "src"
    / "sources"
    / "works"
    / "catholic-church"
    / "ordo-lectionum-missae"
    / "editions"
    / "latin-editio-typica-altera-1981"
    / "passages"
    / "feriae-quadragesimae-219-256.toml"
)
FORBIDDEN_COLLECT_SNIPPET_DIGESTS = {
    67: {"3fcad3a774378ec8fbc071c25be23935f93dd96cd4c60a1a8c27812f761dbf32"},
    68: {"e52d7fee49d6b4dea48d800d3a45312d9c9e36001f8ae4b3b9d0233fe6895358"},
    73: {"8551f0822cebcd4e74416579e1d0785189b3b9082871d5fe0ba1bd7f6d841d47"},
}
TEXT_FREE_REMOTE_COLLECT_NOTES = {
    "saint-john-xxiii-pope",
    "saint-john-paul-ii-pope",
    "saint-paul-vi-pope",
    "saint-maximilian-mary-kolbe-priest-martyr",
    "saint-teresa-calcutta-virgin",
    "saints-andrew-kim-tae-gon-priest",
    "saint-faustina-kowalska-virgin",
    "saints-andrew-dung-lac-priest-companions",
}

sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402


def load_tool(name: str):
    path = ROOT / "tools" / name
    loader = SourceFileLoader(f"_postconciliar_{name.replace('-', '_')}", str(path))
    spec = spec_from_loader(loader.name, loader)
    module = module_from_spec(spec)
    loader.exec_module(module)
    return module


propers_tool = load_tool("mass-propers")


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
        form_name = str(form.get("name") or "")
        for proper in form.get("propers") or []:
            if isinstance(proper, dict):
                yield form_name, proper


class PostconciliarContentIntegrityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.document = _calendars.load_document(
            CALENDARS, "postconciliar", effective=False
        )
        cls.rows = list(masses(cls.document))
        cls.ordinary = tomllib.loads(ORDINARY_INVENTORY.read_text(encoding="utf-8"))
        cls.translations = tomllib.loads(
            TRANSLATION_INVENTORY.read_text(encoding="utf-8")
        )
        cls.sanctoral = tomllib.loads(
            SANCTORAL_INVENTORY.read_text(encoding="utf-8")
        )

    def test_lenten_passage_distinguishes_optional_masses_from_weekdays(self):
        """Marginal numbers for optional formularies are not weekday identities."""
        passage = tomllib.loads(LENT_WEEKDAY_PASSAGE.read_text(encoding="utf-8"))
        context = str(passage.get("context") or "")
        self.assertIn("nn. 224-235, 237-242, 244-249 and 251-256", context)
        self.assertIn("nn. 236, 243 and 250 are optional Masses", context)
        self.assertIn("are not weekday identities", context)
        self.assertNotIn("The remaining weekdays, nn. 224-256", context)

    def test_ferial_open_collation_claim_is_settled_at_323_entries(self):
        """The open-collation prose reflects the landed weekday census."""
        items = "\n".join(str(item) for item in self.document["open_collation_items"])
        self.assertIn("323 weekday entries", items)
        self.assertNotIn("this index still carries none of them", items)

        rubrics = yaml.safe_load(
            (CALENDARS / "postconciliar" / "rubrics.yaml").read_text(
                encoding="utf-8"
            )
        )
        carried_rules = {
            row["id"]: re.compile(row.get("key_matches") or "|".join(map(re.escape, row["keys"])))
            for row in rubrics["assignment"]
            if ("weekday" in str(row.get("id") or "") or row.get("id") == "ash-wednesday-carried")
            and str(row.get("id") or "").endswith("-carried")
        }
        self.assertEqual(len(carried_rules), 10)
        weekday_keys = {
            mass["key"]
            for _, _, mass in self.rows
            if any(rule.fullmatch(mass["key"]) for rule in carried_rules.values())
        }
        self.assertEqual(len(weekday_keys), 323)

    def test_seven_commons_preserve_every_2002_form_and_its_choices(self):
        expected_forms = {
            "commune-dedicationis-ecclesiae": 2,
            "commune-beatae-mariae-virginis": 11,
            "commune-martyrum": 14,
            "commune-pastorum": 12,
            "commune-doctorum-ecclesiae": 2,
            "commune-virginum": 4,
            "commune-sanctorum": 15,
        }
        counts = Counter()
        observed = {}
        for section, _, mass in self.rows:
            if section != "common":
                continue
            key = mass["key"]
            self.assertEqual(mass["text_status"]["state"], "partial", key)
            self.assertEqual(mass["text_status"]["scope"], "missal-formulary", key)
            self.assertNotIn("common_from", mass, key)
            observed[key] = len(mass["forms"])
            for form in mass["forms"]:
                self.assertIn("2002", form["name"])
                # The Missal's own five slots; the readings are borrowed and
                # have their own test below.
                missal = [proper for proper in form["propers"] if "takes_from" not in proper]
                alternatives = Counter(proper["name"] for proper in missal)
                self.assertEqual(len(alternatives), 5, (key, form["id"]))
                counts.update(alternatives)
                for proper in missal:
                    if alternatives[proper["name"]] > 1:
                        self.assertEqual(proper["ordinary_disposition"]["kind"], "alternative")
                    if not proper.get("text"):
                        self.assertEqual(proper["text_status"]["body_status"], "held-unpublished")
        self.assertEqual(observed, expected_forms)
        self.assertEqual(counts, {
            "Entrance Antiphon": 94, "Collect": 78, "Prayer over the Offerings": 63,
            "Communion Antiphon": 93, "Prayer after Communion": 62,
        })

    def test_every_common_form_offers_readings_its_common_lists(self):
        """Each form borrows readings the Ordo refers to that very Common.

        The citation gives the celebration's entry and the Common's, so a row
        borrowed from the wrong Common, or into the wrong slot, fails here.
        """
        first_entry = {
            "commune-dedicationis-ecclesiae": 701,
            "commune-beatae-mariae-virginis": 707,
            "commune-martyrum": 713,
            "commune-pastorum": 719,
            "commune-doctorum-ecclesiae": 725,
            "commune-virginum": 731,
            "commune-sanctorum": 737,
        }
        # Every Common prints its six entries in one order.
        entries = {
            "First Reading": (0, 1, 3),
            "Responsorial Psalm": (2,),
            "Second Reading": (3,),
            "Gospel Acclamation": (4,),
            "Gospel": (5,),
        }
        required = ["First Reading", "Responsorial Psalm", "Gospel Acclamation", "Gospel"]
        citation = re.compile(r"OLM 1981 n\. (\d{3}): n\. (\d{3}), (\d{1,2})")
        by_key = {mass["key"]: mass for _, _, mass in self.rows}
        for section, _, mass in self.rows:
            if section != "common":
                continue
            for form in mass["forms"]:
                where = (mass["key"], form["id"])
                rows = [proper for proper in form["propers"] if "takes_from" in proper]
                slots = Counter(proper["name"] for proper in rows)
                self.assertEqual([name for name in required if not slots[name]], [], where)
                names = [proper["name"] for proper in form["propers"]]
                last_collect = max(i for i, name in enumerate(names) if name == "Collect")
                offerings = names.index("Prayer over the Offerings")
                self.assertEqual(offerings - last_collect - 1, len(rows), where)
                chosen = {}
                for proper in rows:
                    name, taken = proper["name"], proper["takes_from"]
                    self.assertEqual(taken["proper"], name, where)
                    found = citation.fullmatch(taken["citation"])
                    self.assertIsNotNone(found, (where, taken["citation"]))
                    entry, common_entry, number = found.groups()
                    self.assertIn(
                        int(common_entry) - first_entry[mass["key"]], entries[name],
                        (where, taken["citation"]),
                    )
                    source = by_key[taken["mass"]]
                    self.assertIn(f"n. {entry}", source["notes"], (where, taken["mass"]))
                    held = [row for _, row in direct_propers(source) if row["name"] == name]
                    self.assertEqual(len(held), 1, (where, taken["mass"], name))
                    self.assertTrue(held[0]["verses"], (where, taken["mass"], name))
                    chosen.setdefault(name, []).append((common_entry, number))
                    # One reading needs no choice; several are one choice.
                    self.assertEqual(
                        "ordinary_disposition" in proper, slots[name] > 1, (where, name)
                    )
                for name, options in chosen.items():
                    self.assertEqual(len(set(options)), len(options), (where, name))
            _, problems = _calendars.resolve_propers(self.document, mass, appointments=True)
            self.assertEqual(problems, [], mass["key"])

    def test_every_common_heading_points_to_a_typed_common(self):
        """A Missal heading is a source-backed choice, not a dangling string."""
        common_keys = {
            str(mass["key"])
            for section_name, body, mass in self.rows
            if section_name == "common" or body.get("kind") == "common"
        }
        by_key = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        self.assertLessEqual(COMMON_HEADING_MASSES, set(by_key))
        references = []
        for _, _, mass in self.rows:
            pointer = mass.get("common_from")
            if pointer is None:
                continue
            references.append((mass, pointer))

        self.assertTrue(references, "the calendar records no Antiphonary Common headings")
        self.assertLessEqual(
            COMMON_HEADING_MASSES,
            {str(mass.get("key") or "") for mass, _ in references},
        )
        for mass, pointer in references:
            key = str(mass.get("key") or "")
            status = mass.get("text_status", {})
            self.assertEqual(status.get("scope"), "missal-formulary", key)
            self.assertIn(status.get("state"), {"partial", "unavailable"}, key)
            self.assertEqual(bool(list(direct_propers(mass))), status["state"] == "partial", key)
            self.assertIsInstance(pointer, dict, key)
            self.assertEqual(pointer.get("scope"), "missal-antiphons", key)
            if key == "our-lady-loreto":
                self.assertIn("inscription-beatae-mariae-virginis-de-loreto-2019", pointer["source_id"])
            else:
                self.assertEqual(pointer.get("source_id"), COMMON_POINTER_SOURCE, key)
            self.assertTrue(str(pointer.get("locus") or "").strip(), key)

            options = pointer.get("options")
            self.assertIsInstance(options, list, key)
            self.assertTrue(options, key)
            for option in options:
                self.assertIsInstance(option, dict, key)
                self.assertLessEqual(set(option), {"mass", "selection"}, (key, option))
                self.assertIn(str(option.get("mass") or ""), common_keys, (key, option))
                if "selection" in option:
                    self.assertTrue(str(option["selection"]).strip(), (key, option))

    def test_august_seventh_has_two_source_distinct_memorial_candidates(self):
        """OLM nn. 615-616 must never collapse into a joined title or Mass forms."""
        by_key = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        expected = {
            "saints-sixtus-ii-pope-companions-martyrs": {
                "name": "Saints Sixtus II, Pope, and Companions, Martyrs",
                "registry": "pc-08-07",
                "locus": "n. 615",
                "refs": {
                    "First Reading": "Wisdom 3:1-9",
                    "Responsorial Psalm": "Psalm 126:1-2ab, 2cd-3, 4-5, 6",
                    "Gospel Acclamation": "James 1:12",
                    "Gospel": "Matthew 10:28-33",
                },
            },
            "saint-cajetan-priest": {
                "name": "Saint Cajetan, Priest",
                "registry": "pc-08-07-cajetan",
                "locus": "n. 616",
                "refs": {
                    "First Reading": "Sirach 2:7-13",
                    "Responsorial Psalm": "Psalm 112:1-2, 3-4, 5-7a, 7b-8, 9",
                    "Gospel Acclamation": "Matthew 5:3",
                    "Gospel": "Luke 12:32-34",
                },
            },
        }

        source_formularies = {mass["key"] for section, _, mass in self.rows if section == "weekday-orations"}
        self.assertEqual(source_formularies, {"ot-1", "ot-34"})
        self.assertTrue(all(not by_key[key].get("registry") for key in source_formularies))
        registries = [str(mass["registry"]) for _, _, mass in self.rows if mass["key"] not in source_formularies]
        self.assertEqual(len(registries), len(set(registries)))
        for key, wanted in expected.items():
            mass = by_key[key]
            self.assertEqual(mass.get("name"), wanted["name"], key)
            self.assertEqual(mass.get("registry"), wanted["registry"], key)
            self.assertEqual(mass.get("date"), "08-07", key)
            self.assertEqual(mass.get("rank"), "Optional memorial", key)
            self.assertEqual(mass.get("kind"), "sanctoral", key)
            self.assertNotIn("forms", mass, key)
            notes = str(mass.get("notes") or "")
            self.assertIn("artifact page 354, printed page 300", notes, key)
            self.assertIn(wanted["locus"], notes, key)
            self.assertIn("no lectionary text is reproduced", notes.casefold(), key)

            refs = {}
            for _, proper in direct_propers(mass):
                verses = proper.get("verses")
                if verses:
                    self.assertEqual(proper.get("source"), "scripture", (key, proper))
                    self.assertEqual(len(verses), 1, (key, proper))
                    refs[str(proper.get("name") or "")] = verses[0].get("ref")
            self.assertEqual(refs, wanted["refs"], key)

    def test_split_formularies_retain_exact_ordo_page_provenance(self):
        """Migrated citation sets remain bound to their already-read page images."""
        expected = {
            "saint-fabian-pope-martyr": (514, 328, 274),
            "saint-sebastian-martyr": (515, 328, 274),
            "saint-blaise-bishop-martyr": (525, 331, 277),
            "saint-ansgar-bishop": (526, 331, 277),
            "saint-peter-chanel-priest-martyr": (556, 339, 285),
            "saints-nereus-achilleus-martyrs": (562, 341, 287),
            "saint-pancras-martyr": (563, 341, 287),
            "saint-bede-venerable-priest-doctor-church": (567, 342, 288),
            "saint-gregory-vii-pope": (568, 342, 288),
            "saint-mary-magdalene-pazzi-virgin": (569, 342, 288),
            "saint-eusebius-vercelli-bishop": (611, 353, 299),
            "saint-robert-bellarmine-bishop-doctor-church": (641, 360, 306),
            "saints-denis-bishop-companions-martyrs": (654, 364, 310),
            "saint-john-leonardi-priest": (655, 364, 310),
            "saints-john-brebeuf-isaac-jogues-priests": (662, 365, 311),
            "saint-paul-cross-priest": (663, 366, 312),
            "saint-clement-i-pope-martyr": (682, 370, 316),
            "saint-columban-abbot": (683, 370, 316),
        }
        by_key = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        for key, (number, artifact_page, printed_page) in expected.items():
            notes = str(by_key[key].get("notes") or "")
            self.assertIn(
                f"artifact page {artifact_page}, printed page {printed_page}, "
                f"n. {number}",
                notes,
                key,
            )
            self.assertIn("identity-only Common records", notes, key)
            self.assertIn("no lectionary text is reproduced", notes.casefold(), key)

    def test_recovered_sanctoral_formularies_match_exact_ordo_citations(self):
        """The eleven recovered page loci stay bound to singular identities."""
        expected = {
            "saint-jerome-emiliani": (
                "Saint Jerome Emiliani", "pc-02-08", "02-08", 529, 332, 278,
                [
                    ("First Reading", "Tobit 12:6-13"),
                    ("Responsorial Psalm", "Psalm 34:2-3, 4-5, 6-7, 8-9, 10-11"),
                    ("Gospel Acclamation", "Matthew 5:3"),
                    ("Gospel", "Mark 10:17-30"),
                    ("Gospel (shorter form)", "Mark 10:17-27"),
                ],
            ),
            "saint-george-martyr": (
                "Saint George, Martyr", "pc-04-23", "04-23", 553, 338, 284,
                [
                    ("First Reading", "Revelation 21:5-7"),
                    ("Responsorial Psalm", "Psalm 126:1-2ab, 2cd-3, 4-5, 6"),
                    ("Gospel Acclamation", "1 Peter 4:14"),
                    ("Gospel", "Luke 9:23-26"),
                ],
            ),
            "saint-paulinus-nola-bishop": (
                "Saint Paulinus of Nola, Bishop", "pc-06-22", "06-22", 584, 346, 292,
                [
                    ("First Reading", "2 Corinthians 8:9-15"),
                    ("Responsorial Psalm", "Psalm 40:2, 4ab, 7-8a, 8b-9, 10"),
                    ("Gospel Acclamation", "Matthew 5:3"),
                    ("Gospel", "Luke 12:32-34"),
                ],
            ),
            "saints-john-fisher-bishop-thomas-more": (
                "Saints John Fisher, Bishop, and Thomas More, Martyrs",
                "pc-06-22-fisher-more", "06-22", 585, 346, 292,
                [
                    ("First Reading", "1 Peter 4:12-19"),
                    ("Responsorial Psalm", "Psalm 126:1-2ab, 2cd-3, 4-5, 6"),
                    ("Gospel Acclamation", "Matthew 5:10"),
                    ("Gospel", "Matthew 10:34-39"),
                ],
            ),
            "saint-louis": (
                "Saint Louis", "pc-08-25", "08-25", 630, 357, 303,
                [
                    ("First Reading", "Isaiah 58:6-11"),
                    ("Responsorial Psalm", "Psalm 112:1-2, 3-4, 5-7a, 7b-8, 9"),
                    ("Gospel Acclamation", "John 13:34"),
                    ("Gospel", "Matthew 22:34-40"),
                ],
            ),
            "saint-joseph-calasanz-priest": (
                "Saint Joseph Calasanz, Priest", "pc-08-25-calasanz", "08-25",
                631, 358, 304,
                [
                    ("First Reading", "1 Corinthians 12:31-13:13"),
                    ("First Reading (shorter form)", "1 Corinthians 13:4-13"),
                    ("Responsorial Psalm", "Psalm 34:2-3, 4-5, 6-7, 8-9, 10-11"),
                    ("Gospel Acclamation", "John 15:9b, 5b"),
                    ("Gospel", "Matthew 18:1-5"),
                ],
            ),
            "saint-wenceslaus-martyr": (
                "Saint Wenceslaus, Martyr", "pc-09-28", "09-28", 646, 362, 308,
                [
                    ("First Reading", "1 Peter 3:14-17"),
                    ("Responsorial Psalm", "Psalm 126:1-2ab, 2cd-3, 4-5, 6"),
                    ("Gospel Acclamation", "Matthew 5:10"),
                    ("Gospel", "Matthew 10:34-39"),
                ],
            ),
            "saint-hedwig-religious": (
                "Saint Hedwig, Religious", "pc-10-16", "10-16", 658, 365, 311,
                [
                    ("First Reading", "Sirach 26:1-4, 16-21"),
                    ("Responsorial Psalm", "Psalm 128:1-2, 3, 4-5"),
                    ("Gospel Acclamation", "John 8:31b-32"),
                    ("Gospel", "Mark 3:31-35"),
                ],
            ),
            "saint-margaret-mary-alacoque-virgin": (
                "Saint Margaret Mary Alacoque, Virgin", "pc-10-16-alacoque",
                "10-16", 659, 365, 311,
                [
                    ("First Reading", "Ephesians 3:14-19"),
                    ("Responsorial Psalm", "Psalm 23:1-3, 4, 5, 6"),
                    ("Gospel Acclamation", "Matthew 11:25"),
                    ("Gospel", "Matthew 11:25-30"),
                ],
            ),
            "saint-margaret-scotland": (
                "Saint Margaret of Scotland", "pc-11-16", "11-16", 676, 369, 315,
                [
                    ("First Reading", "Isaiah 58:6-11"),
                    ("Responsorial Psalm", "Psalm 112:1-2, 3-4, 5-7a, 7b-8, 9"),
                    ("Gospel Acclamation", "John 13:34"),
                    ("Gospel", "John 15:9-17"),
                ],
            ),
            "saint-gertrude-virgin": (
                "Saint Gertrude, Virgin", "pc-11-16-gertrude", "11-16",
                677, 369, 315,
                [
                    ("First Reading", "Ephesians 3:14-19"),
                    ("Responsorial Psalm", "Psalm 23:1-3, 4, 5, 6"),
                    ("Gospel Acclamation", "John 15:9b, 5b"),
                    ("Gospel", "John 15:1-8"),
                ],
            ),
        }
        by_key = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        landed = self.sanctoral["landed"]
        landed_masses = landed["masses"]
        self.assertEqual(len(landed_masses), 181)
        self.assertEqual(len(landed_masses), len(set(landed_masses)))
        self.assertIn("181 Masses and 750 Lectionary citations", landed["what"])
        self.assertLessEqual(set(expected), set(landed_masses))
        for key, wanted in expected.items():
            name, registry, date, number, artifact_page, printed_page, refs = wanted
            mass = by_key[key]
            self.assertEqual(mass.get("name"), name, key)
            self.assertEqual(mass.get("registry"), registry, key)
            self.assertEqual(mass.get("date"), date, key)
            self.assertEqual(mass.get("rank"), "Optional memorial", key)
            self.assertEqual(mass.get("kind"), "sanctoral", key)
            self.assertNotIn("forms", mass, key)
            self.assertEqual(
                mass.get("text_status"), COMMON_REFERRAL_FORMULARY_STATUS, key
            )

            notes = str(mass.get("notes") or "")
            self.assertIn(
                f"artifact page {artifact_page}, printed page {printed_page}, "
                f"n. {number}",
                notes,
                key,
            )
            self.assertIn("identity-only Common records", notes, key)
            self.assertIn("no lectionary wording is reproduced", notes.casefold(), key)

            observed = []
            for _, proper in direct_propers(mass):
                verses = proper.get("verses")
                if not verses:
                    continue
                self.assertEqual(proper.get("source"), "scripture", (key, proper))
                self.assertEqual(len(verses), 1, (key, proper))
                observed.append((proper.get("name"), verses[0].get("ref")))
            self.assertEqual(observed, refs, key)

    @unittest.skipUnless(shutil.which("node"), "node is required for reader adapters")
    def test_common_referral_readings_do_not_claim_a_complete_missal(self):
        """The memorial keeps its own Collect and four readings when its partial-form status is projected."""
        key = "saint-thomas-aquinas-priest-doctor-church"
        source = next(mass for _, _, mass in self.rows if mass["key"] == key)
        self.assertEqual(source.get("text_status"), COMMON_REFERRAL_FORMULARY_STATUS)
        public_status = propers_tool.public_text_status(source["text_status"])
        self.assertEqual(
            public_status, {"state": "partial", "scope": "missal-formulary"}
        )
        structure = read_json("structure/propers/postconciliar.json", ROOT)
        # Use this Mass's actual public reading events, with the source-owned
        # status projected by the same function used by calendar_structure.
        structure["masses"] = [mass for mass in structure["masses"] if mass["key"] == key]
        self.assertEqual(len(structure["masses"]), 1)
        self.assertEqual([p["name"] for p in structure["masses"][0]["propers"]],
                         ["Collect", "First Reading", "Responsorial Psalm", "Gospel Acclamation", "Gospel"])
        bridge = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const C = require('./src/web/browser/liturgy/reader-state.js');
const A = require('./src/web/browser/liturgy/reader-state-adapters.js');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const mass = input.structure.masses[0];
const results = [];
for (const language of ['la', 'en']) {
  const request = {
    schema: C.STATE_SCHEMA, entrance: 'propers', civilDate: null,
    edition: {id: 'postconciliar'}, formulary: {id: mass.key, type: mass.kind},
    bible: {id: 'douay-rheims', numbering: 'vulgate'},
    languages: {orations: language}, requestedMode: 'read',
    options: {ordinary: false, legitimate: {}}, coverage: [],
    unresolvedChoices: [], sourceHooks: []
  };
  delete mass.text_status;
  const before = A.adaptPropers({request, structure: input.structure});
  mass.text_status = input.status;
  const after = A.adaptPropers({request, structure: input.structure});
  assert.deepEqual(after.events, before.events);
  const scope = 'formulary:' + mass.key;
  results.push({language, events: after.events.length,
    before: before.coverage.find(row => row.scope === scope),
    after: after.coverage.find(row => row.scope === scope)});
}
process.stdout.write(JSON.stringify(results));
"""
        completed = subprocess.run(
            ["node", "-e", bridge], cwd=ROOT, check=True, capture_output=True,
            text=True, input=json.dumps({"structure": structure, "status": public_status}),
        )
        results = json.loads(completed.stdout)
        self.assertEqual([row["language"] for row in results], ["la", "en"])
        for row in results:
            with self.subTest(language=row["language"]):
                self.assertEqual(row["events"], 5)
                collect_gap = {"kind": "text-not-held", "count": 1, "repositoryTerm": "proper-body",
                               "claims": [{"proper": "Collect", "cycle": None}]}
                self.assertEqual(row["before"], {
                    "state": "supported", "scope": "formulary:" + key,
                    "completeness": "partial", "reasons": [collect_gap],
                })
                self.assertEqual(row["after"], {
                    "state": "supported", "scope": "formulary:" + key,
                    "completeness": "partial", "reasons": [{
                        "kind": "text-not-held", "sourceKind": "source-declared-partial",
                        "sourceId": None,
                    }, collect_gap],
                })

    def test_exceptional_rites_state_and_project_nonfull_ordinary_frames(self):
        """A formulary that is no Mass of a day never inherits a full Mass frame.

        Palm Sunday, Holy Thursday evening, Good Friday, the Easter Vigil and the
        long Vigil of Pentecost have an order of their own in the inventory.
        """
        expected = {
            "ot-1": "none",
            "ot-34": "none",
        }
        # 2026-10-19 (C2 G7): IGMR 64 seats the Sequence before the Alleluia,
        # so the Easter, Pentecost Day and Corpus Christi forms take the full
        # frame and no longer withhold it.
        own_order = {(frame["mass"], frame["form_id"]) for frame in tomllib.loads(
            (ROOT / "src/sources/inventories/postconciliar-ordo-missae-v1.toml").read_text(encoding="utf-8")
        )["special_mass_frames"]}
        self.assertLessEqual({
            ("palm-sunday", "main"), ("mass-of-the-lords-supper", "main"), ("good-friday", "main"),
            ("easter-vigil", "main"), ("pentecost", "extended-vigil"),
        }, own_order)
        source = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        generated = propers_tool.calendar_structure(
            CALENDARS, "postconciliar", propers_tool.book_tokens()
        )
        emitted = {str(mass.get("key") or ""): mass for mass in generated["masses"]}

        self.assertEqual(
            {
                key: mass["ordinary_frame"]["applicability"]
                for key, mass in source.items()
                if "ordinary_frame" in mass
            },
            expected,
        )

        for key, applicability in expected.items():
            frame = source[key].get("ordinary_frame")
            self.assertIsInstance(frame, dict, key)
            self.assertEqual(frame.get("applicability"), applicability, key)
            self.assertTrue(str(frame.get("basis") or "").strip(), key)
            self.assertEqual(emitted[key].get("ordinary_frame"), frame, key)

        observed_forms = {}
        for key, mass in source.items():
            for form in mass.get("forms") or []:
                if "ordinary_frame" in form:
                    observed_forms[(key, str(form.get("id") or ""))] = form[
                        "ordinary_frame"
                    ]["applicability"]
        self.assertEqual(observed_forms, {})

        for key in ("chrism-mass", "easter-sunday", "corpus-christi"):
            self.assertNotIn("ordinary_frame", source[key], key)
            self.assertNotIn("ordinary_frame", emitted[key], key)

    def test_same_date_optional_memorials_have_distinct_mass_identities(self):
        """Calendar alternatives are choices, never forms of one celebration."""
        expected = {
            "01-20": ["saint-fabian-pope-martyr", "saint-sebastian-martyr"],
            "02-03": ["saint-blaise-bishop-martyr", "saint-ansgar-bishop"],
            "02-08": ["saint-jerome-emiliani", "saint-josephine-bakhita-virgin"],
            "04-23": ["saint-george-martyr", "saint-adalbert-bishop-martyr"],
            "04-28": ["saint-peter-chanel-priest-martyr", "saint-louis-grignion-montfort-priest"],
            "05-12": ["saints-nereus-achilleus-martyrs", "saint-pancras-martyr"],
            "05-25": ["saint-bede-venerable-priest-doctor-church", "saint-gregory-vii-pope", "saint-mary-magdalene-pazzi-virgin"],
            "06-22": ["saint-paulinus-nola-bishop", "saints-john-fisher-bishop-thomas-more"],
            "08-02": ["saint-eusebius-vercelli-bishop", "saint-peter-julian-eymard-priest"],
            "08-25": ["saint-louis", "saint-joseph-calasanz-priest"],
            "09-17": ["saint-robert-bellarmine-bishop-doctor-church", "saint-hildegard-bingen-virgin-doctor-church"],
            "09-28": ["saint-wenceslaus-martyr", "saints-lawrence-ruiz-companions-martyrs"],
            "10-09": ["saints-denis-bishop-companions-martyrs", "saint-john-leonardi-priest", "saint-john-henry-newman-priest-doctor"],
            "10-16": ["saint-hedwig-religious", "saint-margaret-mary-alacoque-virgin"],
            "10-19": ["saints-john-brebeuf-isaac-jogues-priests", "saint-paul-cross-priest"],
            "11-16": ["saint-margaret-scotland", "saint-gertrude-virgin"],
            "11-23": ["saint-clement-i-pope-martyr", "saint-columban-abbot"],
        }
        by_date: dict[str, list[dict]] = {}
        for _, _, mass in self.rows:
            by_date.setdefault(str(mass.get("date") or ""), []).append(mass)

        registries = []
        for date, keys in expected.items():
            rows = [mass for mass in by_date[date] if mass["key"] in keys]
            self.assertEqual([mass["key"] for mass in rows], keys, date)
            self.assertTrue(all(mass["rank"] == "Optional memorial" for mass in rows))
            self.assertTrue(all(";" not in mass["name"] for mass in rows))
            self.assertTrue(all("forms" not in mass for mass in rows))
            registries.extend(mass["registry"] for mass in rows)
        self.assertEqual(len(registries), 36)
        self.assertEqual(len(set(registries)), 36)
        self.assertFalse(
            any(mass.get("rank") == "Optional memorials" for _, _, mass in self.rows)
        )

    def test_remote_collect_notes_retain_no_exact_english_snippet(self):
        """A reviewed remote formulary is not a stored or publishable exemplar."""
        by_key = {str(mass.get("key") or ""): mass for _, _, mass in self.rows}
        canonical_absence = (
            "No authoritative English exemplar is retained for this Collect; "
            "no English wording is carried or published from this source record."
        )
        for key in TEXT_FREE_REMOTE_COLLECT_NOTES:
            notes = str(by_key[key].get("notes") or "")
            self.assertIn(canonical_absence, notes, key)
            folded = notes.casefold()
            for contradictory in (
                "publishable",
                "may be published",
                "not landed",
                "nothing is landed",
                "unlandable",
            ):
                self.assertNotIn(contradictory, folded, (key, contradictory))
            self.assertNotRegex(notes, r"(?i)proper Collect\s*\(", key)

            for length, forbidden in FORBIDDEN_COLLECT_SNIPPET_DIGESTS.items():
                observed = {
                    hashlib.sha256(notes[start : start + length].encode()).hexdigest()
                    for start in range(max(0, len(notes) - length + 1))
                }
                self.assertTrue(observed.isdisjoint(forbidden), key)

    def test_any_surviving_placeholder_is_bound_to_tracked_gap_evidence(self):
        """A source gap may survive, but generic filler may not explain itself."""
        for _, _, mass in self.rows:
            placeholders = [
                proper
                for _, proper in direct_propers(mass)
                if proper.get("name") == "Placeholder"
            ]
            if not placeholders:
                continue

            key = str(mass.get("key") or "")
            self.assertEqual(len(placeholders), 1, key)
            self.assertEqual(sum(1 for _ in direct_propers(mass)), 1, key)
            proper = placeholders[0]
            self.assertEqual(proper.get("source"), "composed", key)
            self.assertEqual(str(proper.get("text") or "").strip(), PLACEHOLDER_TEXT, key)
            for forbidden in (
                "verses",
                "cycles",
                "weekday_cycles",
                "takes_from",
                "translations",
            ):
                self.assertNotIn(forbidden, proper, (key, forbidden))

            notes = str(mass.get("notes") or "")
            records = TRACKED_EVIDENCE.findall(notes)
            self.assertTrue(records, f"{key}: placeholder cites no tracked gap record")
            for record in records:
                self.assertTrue((ROOT / record).is_file(), (key, record))

    def test_english_ledger_accounts_for_every_slot_it_claims(self):
        """Coverage may be incomplete, but it may not be silent or stale."""
        coverage = propers_tool.english_coverage(CALENDARS, "postconciliar")
        self.assertIsNotNone(coverage)
        self.assertEqual(coverage["outside_the_ledger"], 0, coverage)
        self.assertEqual(coverage["unaccounted"], 0, coverage)
        self.assertEqual(coverage["unmatched_records"], 0, coverage)
        self.assertEqual(coverage["stale_translation_records"], 0, coverage)

    def test_saint_augustine_collect_is_an_explicit_text_free_witness_gap(self):
        """A known Missal slot stays visible without inventing either language."""
        key = "saint-augustine-bishop-doctor-church"
        source = {
            str(mass.get("key") or ""): mass for _, _, mass in self.rows
        }[key]
        source_status = {
            "state": "partial",
            "scope": "missal-formulary",
            "reasons": [
                {
                    "kind": "witness-gap",
                    "source_id": (
                        "edition.catholic-church.missale-romanum."
                        "vatican-typica-tertia-reimpressio-emendata-2008"
                    ),
                }
            ],
        }
        self.assertEqual(source.get("text_status"), source_status)

        collects = [
            proper
            for _, proper in direct_propers(source)
            if proper.get("name") == "Collect"
        ]
        self.assertEqual(len(collects), 1)
        collect = collects[0]
        self.assertEqual(collect.get("source"), "composed")
        self.assertEqual(
            collect.get("text_status"),
            {
                "state": "unavailable",
                "scope": "proper-body",
                "reasons": source_status["reasons"],
            },
        )
        for body_field in ("text", "incipit", "latin", "translations"):
            self.assertNotIn(body_field, collect)

        english_rows = [
            row
            for row in self.translations.get("untranslated") or []
            if row.get("mass") == key and row.get("proper") == "Collect"
        ]
        self.assertEqual(len(english_rows), 1)
        self.assertEqual(
            {
                field: english_rows[0].get(field)
                for field in (
                    "form_id",
                    "cycle",
                    "occurrence",
                    "lang",
                    "extent",
                    "availability",
                    "reason",
                )
            },
            {
                "form_id": "main",
                "cycle": "all",
                "occurrence": 1,
                "lang": "en",
                "extent": "body",
                "availability": "unavailable",
                "reason": {
                    "kind": "rights-withheld",
                    "source_id": "artifact.catholic-church.missale-romanum.australian-liturgy-us-emissal-2021.publisher-html-4ea52314",
                    "surfaces": ["corpus-data", "public-git", "command-line", "download"],
                },
            },
        )
        self.assertIn("https://rmhealey.com/docs/RMU/#Aug28", english_rows[0]["note"])
        for body_field in ("text", "translation", "translations"):
            self.assertNotIn(body_field, english_rows[0])

        generated = propers_tool.calendar_structure(
            CALENDARS, "postconciliar", propers_tool.book_tokens()
        )
        public_mass = next(mass for mass in generated["masses"] if mass["key"] == key)
        self.assertEqual(
            public_mass.get("text_status"),
            {"state": "partial", "scope": "missal-formulary"},
        )
        public_collect = next(
            proper
            for proper in public_mass["propers"]
            if proper.get("name") == "Collect"
        )
        self.assertEqual(
            public_collect.get("text_status"),
            {"state": "unavailable", "scope": "proper-body"},
        )
        self.assertIsNone(public_collect.get("text"))
        self.assertIsNone(public_collect.get("latin"))
        self.assertNotIn("reasons", public_mass["text_status"])
        self.assertNotIn("reasons", public_collect["text_status"])
        self.assertEqual(
            public_collect.get("untranslated"),
            [
                {
                    "target": {
                        "mass": key,
                        "form_id": "main",
                        "proper": "Collect",
                        "cycle": "all",
                        "occurrence": 1,
                        "extent": "body",
                    },
                    "lang": "en",
                    "state": "rights-restricted",
                }
            ],
        )
        self.assertNotIn("reason", public_collect["untranslated"][0])
        latin = next(
            row for row in public_collect["languages"] if row.get("lang") == "la"
        )
        self.assertEqual(
            {field: latin.get(field) for field in ("status", "held", "available")},
            {"status": "unavailable", "held": False, "available": False},
        )
        english = next(
            row for row in public_collect["languages"] if row.get("lang") == "en"
        )
        self.assertEqual(
            {field: english.get(field) for field in ("status", "held", "available")},
            {"status": "rights-withheld", "held": False, "available": False},
        )
        self.assertEqual(english.get("reason"), "rights-restricted")

        shown = subprocess.run(
            [
                str(ROOT / "tools" / "tpt"),
                "mass-today",
                "show",
                "--date",
                "2026-08-28",
                "--calendar",
                "postconciliar",
                "--lang",
                "la",
                "--format",
                "text",
                "--plain",
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        self.assertIn("Saint Augustine, Bishop and Doctor of the Church", shown)
        self.assertRegex(shown, r"(?s)Collect\s+Latin text unavailable")

        shown_english = subprocess.run(
            [
                str(ROOT / "tools" / "tpt"),
                "mass-today",
                "show",
                "--date",
                "2026-08-28",
                "--calendar",
                "postconciliar",
                "--lang",
                "en",
                "--format",
                "text",
                "--plain",
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        self.assertIn("Saint Augustine, Bishop and Doctor of the Church", shown_english)
        self.assertRegex(
            shown_english,
            r"(?s)Collect\s+English translation unavailable: rights restricted; Latin text unavailable",
        )

    def test_mass_today_preserves_rights_copy_when_latin_is_unavailable(self):
        """Human output distinguishes restricted English from absent Latin."""

        target, = [record for record in self.translations["untranslated"]
                   if (record["mass"], record["form_id"], record["proper"], record["occurrence"])
                   == ("nativity", "dawn", "Prayer after Communion", 1)]
        self.assertEqual(target["reason"]["kind"], "rights-withheld")
        self.assertEqual(target["reason"]["source_id"],
                         "artifact.catholic-church.missale-romanum.australian-liturgy-us-emissal-2021.publisher-html-4ea52314")
        self.assertIn("https://rmhealey.com/docs/RMU/#Dec25A", target["note"])

        def show(language: str) -> str:
            return subprocess.run(
                [
                    str(ROOT / "tools" / "tpt"),
                    "mass-today",
                    "show",
                    "--date",
                    "2026-12-25",
                    "--calendar",
                    "postconciliar",
                    "--form",
                    "dawn",
                    "--lang",
                    language,
                    "--format",
                    "text",
                    "--plain",
                ],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            ).stdout

        english = show("en")
        restriction = (
            "English translation unavailable: rights restricted; "
            "Latin text unavailable"
        )
        self.assertIn("The Nativity of the Lord", english)
        self.assertEqual(english.count(restriction), 1)
        self.assertEqual(english.rsplit("    Prayer after Communion\n", 1)[1].strip(), restriction)

        latin = show("la")
        self.assertIn("The Nativity of the Lord", latin)
        self.assertEqual(latin.rsplit("    Prayer after Communion\n", 1)[1].strip(), "Latin text unavailable")
        for output in (latin, english):
            self.assertNotIn(target["reason"]["source_id"], output)
            self.assertNotIn(target["note"], output)
        self.assertNotIn("rights restricted", latin)

    def test_unavailable_translation_identity_is_explicit_and_unique(self):
        """Form, cycle, extent, and repeated-slot occurrence are never inferred."""
        masses_by_key = {
            str(mass.get("key") or ""): mass for _, _, mass in self.rows
        }
        records, problems = propers_tool._source_library_records(CALENDARS)
        self.assertEqual(problems, [])
        identities = set()
        for row in self.translations.get("untranslated") or []:
            label = (row.get("mass"), row.get("form_id"), row.get("proper"))
            self.assertEqual(row.get("availability"), "unavailable", label)
            self.assertEqual(row.get("lang"), "en", label)

            form_id = row.get("form_id")
            self.assertIsInstance(form_id, str, label)
            self.assertTrue(form_id.strip(), label)
            mass = masses_by_key.get(str(row.get("mass") or ""))
            self.assertIsNotNone(mass, label)
            forms = mass.get("forms") or []
            if forms:
                form_ids = [form.get("id") for form in forms]
                self.assertTrue(all(form_ids), (label, form_ids))
                self.assertEqual(len(form_ids), len(set(form_ids)), (label, form_ids))
                self.assertNotIn("main", form_ids, (label, form_ids))
                self.assertIn(form_id, form_ids, (label, form_ids))
            else:
                self.assertEqual(form_id, "main", label)
            cycle = row.get("cycle")
            self.assertIn(cycle, {"all", "A", "B", "C", "I", "II"}, label)
            occurrence = row.get("occurrence")
            self.assertIs(type(occurrence), int, label)
            self.assertGreaterEqual(occurrence, 1, label)

            extent = row.get("extent")
            self.assertIn(extent, {"body", "incipit"}, label)
            if extent == "body":
                self.assertNotIn("incipit", row, label)
            else:
                self.assertTrue(str(row.get("incipit") or "").strip(), label)

            reason = row.get("reason")
            self.assertIsInstance(reason, dict, label)
            self.assertIn(reason.get("kind"), {"no-exemplar", "rights-withheld"}, label)
            for forbidden in ("text", "translation", "translations"):
                self.assertNotIn(forbidden, row, (label, forbidden))
            if reason.get("kind") == "no-exemplar":
                for false_provenance in (
                    "rights",
                    "witness",
                    "source_id",
                    "witness_artifact_id",
                    "witness_passage_id",
                ):
                    self.assertNotIn(false_provenance, row, (label, false_provenance))
            elif reason["source_id"].startswith("artifact."):
                source_id = reason["source_id"]
                self.assertIn(source_id, records, label)
                self.assertEqual(records[source_id]["record_type"], "artifact", label)
                self.assertEqual(records[source_id]["rights_status"], "restricted", label)
                self.assertTrue(row.get("note"), label)
                self.assertTrue({"corpus-data", "public-git", "command-line", "download"}.issubset(reason["surfaces"]), label)
                if "witness_artifact_id" in row:
                    self.assertEqual(row["witness_artifact_id"], source_id, label)
                if "witness_passage_id" in row:
                    self.assertEqual(records[row["witness_passage_id"]]["artifact_id"], source_id, label)
                if "quarantined_text_sha256" in row:
                    digests = row["quarantined_text_sha256"]
                    self.assertIsInstance(digests, list, label)
                    self.assertTrue(digests, label)
                    for digest in digests:
                        self.assertRegex(digest, r"\A[0-9a-f]{64}\Z", label)
            else:
                for required in ("witness", "witness_artifact_id"):
                    self.assertTrue(str(row.get(required) or "").strip(), (label, required))
                if "rights" not in row or "source_id" not in row:
                    self.assertNotIn("rights", row, label)
                    self.assertNotIn("source_id", row, label)
                    self.assertTrue(
                        str(row.get("witness_passage_id") or "").strip(),
                        (label, "witness_passage_id"),
                    )
                    self.assertEqual(
                        reason.get("source_id"), row.get("witness_passage_id"), label
                    )
                else:
                    self.assertEqual(row.get("rights"), "permission", label)
                digests = row.get("quarantined_text_sha256")
                self.assertIsInstance(digests, list, label)
                self.assertTrue(digests, label)
                for digest in digests:
                    self.assertRegex(str(digest), r"\A[0-9a-f]{64}\Z", label)

            identity = (
                str(row.get("mass") or ""),
                form_id,
                str(row.get("proper") or ""),
                cycle,
                occurrence,
            )
            self.assertTrue(identity[0], label)
            self.assertTrue(identity[2], label)
            self.assertNotIn(identity, identities, identity)
            identities.add(identity)

    def test_incipit_fallbacks_remain_latin_citation_apparatus(self):
        """A Latin cue is present metadata, never a full English text."""
        for _, _, mass in self.rows:
            for _, proper in direct_propers(mass):
                material = _calendars.incipit_only_of(proper, "en")
                if material is None:
                    continue
                label = (mass.get("key"), proper.get("name"))
                self.assertEqual(proper.get("source"), "scripture", label)
                self.assertTrue(proper.get("verses"), label)
                self.assertEqual(material.get("text"), proper.get("incipit"), label)
                self.assertEqual(material.get("language"), "la", label)
                self.assertEqual(material.get("extent"), "incipit", label)
                self.assertEqual(material.get("requested_language"), "en", label)
                self.assertNotIn("requested_witness", material, label)

    def test_ordinary_uses_every_specific_absence_reason(self):
        """The Ordinary may be incomplete; one generic ICEL bucket may not return."""
        declared = {}
        for row in self.ordinary.get("absences") or []:
            key = str(row.get("key") or "")
            self.assertTrue(key, row)
            self.assertNotEqual(key, "icel")
            self.assertTrue(str(row.get("kind") or "").strip(), key)
            self.assertTrue(str(row.get("what") or "").strip(), key)
            self.assertNotIn(key, declared)
            declared[key] = row

        referenced = set()
        for section in self.ordinary.get("sections") or []:
            holders = [section, *(section.get("elements") or [])]
            for holder in holders:
                for side in ("english", "latin", "spanish"):
                    reason = holder.get(f"absent_{side}")
                    if reason:
                        referenced.add(str(reason))

        for frame in self.ordinary.get("special_mass_frames") or []:
            for part in frame.get("parts") or []:
                referenced |= {str(part[key]) for key in part if key.startswith("absent_")}
        # The generator itself says of a part of the day that Spanish is found outside.
        served = read_json("structure/ordinary/postconciliar.json", ROOT)["absences"]
        referenced |= {row["key"] for row in served if row["count"] and row["kind"] == "outside-layer"}

        self.assertEqual(referenced, set(declared))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
