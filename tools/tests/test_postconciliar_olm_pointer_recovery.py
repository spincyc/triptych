"""Keep recovered OLM pointers and shorter Gospel forms source-exact."""

from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[2]
PROPERS = (
    ROOT / "src" / "sources" / "calendars" / "postconciliar" / "propers.yaml"
)


class PostconciliarOlmPointerRecoveryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        calendar = yaml.safe_load(PROPERS.read_text(encoding="utf-8"))
        cls.masses = {
            mass["key"]: mass
            for section in calendar["sections"].values()
            for mass in section["masses"]
        }

    def mass(self, key: str) -> dict:
        return self.masses[key]

    def form(self, mass: str, form_id: str) -> dict:
        return next(
            form for form in self.mass(mass)["forms"] if form["id"] == form_id
        )

    def proper(self, mass: str, name: str, form_id: str | None = None) -> dict:
        owner = self.form(mass, form_id) if form_id else self.mass(mass)
        return next(proper for proper in owner["propers"] if proper["name"] == name)

    def test_january_four_points_to_the_printed_january_two_acclamation(self) -> None:
        mass = self.mass("christmas-january-4")
        self.assertIn("artifact page 172", mass["notes"])
        self.assertIn("n. 207", mass["notes"])
        self.assertEqual(
            [proper["name"] for proper in mass["propers"]],
            ["First Reading", "Responsorial Psalm", "Gospel Acclamation", "Gospel"],
        )
        self.assertEqual(
            self.proper("christmas-january-4", "Gospel Acclamation")["takes_from"],
            {
                "mass": "christmas-january-2",
                "proper": "Gospel Acclamation",
                "citation": "Cf. n. 205",
            },
        )

    def test_easter_octave_points_to_monday_once_and_in_printed_order(self) -> None:
        monday = self.proper("easter-monday", "Gospel Acclamation")
        self.assertEqual(monday["verses"][0]["ref"], "Psalm 118:24")
        expected_pages = {
            "easter-tuesday": (199, 262),
            "easter-wednesday": (199, 263),
            "easter-thursday": (200, 264),
            "easter-friday": (200, 265),
            "easter-saturday": (200, 266),
        }
        for key, (page, number) in expected_pages.items():
            with self.subTest(mass=key):
                mass = self.mass(key)
                self.assertIn(f"artifact page {page}", mass["notes"])
                self.assertIn(f"n. {number}", mass["notes"])
                names = [proper["name"] for proper in mass["propers"]]
                for name in ("Responsorial Psalm", "Gospel Acclamation", "Gospel"):
                    self.assertEqual(names.count(name), 1)
                psalm_index = names.index("Responsorial Psalm")
                self.assertEqual(
                    names[psalm_index : psalm_index + 3],
                    ["Responsorial Psalm", "Gospel Acclamation", "Gospel"],
                )
                self.assertEqual(
                    self.proper(key, "Gospel Acclamation")["takes_from"],
                    {
                        "mass": "easter-monday",
                        "proper": "Gospel Acclamation",
                        "citation": "ut supra, n. 261",
                    },
                )

    def test_nativity_shorter_gospels_and_date_aliases_match(self) -> None:
        nativity = self.mass("nativity")
        self.assertIn("artifact pages 65-66", nativity["notes"])
        self.assertIn("nn. 13-16", nativity["notes"])
        expected = {
            "vigil": ("Matthew 1:18-25", [(1, 18, 1, 25)]),
            "day": ("John 1:1-5, 9-14", [(1, 1, 1, 5), (1, 9, 1, 14)]),
        }
        for form_id, (reference, ranges) in expected.items():
            with self.subTest(form=form_id):
                source_form = self.form("nativity", form_id)
                alias_form = self.form("nativity-lord", form_id)
                source_names = [proper["name"] for proper in source_form["propers"]]
                alias_names = [proper["name"] for proper in alias_form["propers"]]
                self.assertEqual(
                    source_names[source_names.index("Gospel") : source_names.index("Gospel") + 2],
                    ["Gospel", "Gospel (shorter form)"],
                )
                self.assertEqual(
                    alias_names[alias_names.index("Gospel") : alias_names.index("Gospel") + 2],
                    ["Gospel", "Gospel (shorter form)"],
                )
                shorter = self.proper("nativity", "Gospel (shorter form)", form_id)
                self.assertEqual(shorter["verses"][0]["ref"], reference)
                self.assertEqual(
                    [
                        (
                            row["begin"]["chapter"],
                            row["begin"]["verse"],
                            row["end"]["chapter"],
                            row["end"]["verse"],
                        )
                        for row in shorter["verses"][0]["ranges"]
                    ],
                    ranges,
                )
                self.assertEqual(
                    self.proper("nativity-lord", "Gospel (shorter form)", form_id)[
                        "takes_from"
                    ],
                    {
                        "mass": "nativity",
                        "form": source_form["name"],
                        "proper": "Gospel (shorter form)",
                    },
                )

    def test_the_dated_first_of_january_shows_the_whole_mass(self) -> None:
        """The second listing keeps its own prayers and borrows everything else."""
        dated = self.mass("mary-holy-mother-god")["propers"]
        self.assertEqual([proper["name"] for proper in dated],
                         [proper["name"] for proper in self.mass("mary-mother-of-god")["propers"]])
        for proper in dated:
            if proper["name"] not in {"Collect", "Prayer over the Offerings", "Prayer after Communion"}:
                with self.subTest(proper=proper["name"]):
                    self.assertEqual(proper["takes_from"],
                                     {"mass": "mary-mother-of-god", "proper": proper["name"]})

    def test_the_dated_epiphany_shows_the_whole_day_mass(self) -> None:
        """The second listing keeps its own prayers and borrows everything else."""
        day = self.form("epiphany", "day")
        dated = self.mass("epiphany-lord")["propers"]
        self.assertEqual(
            [proper["name"] for proper in dated], [proper["name"] for proper in day["propers"]]
        )
        own = {"Collect", "Prayer over the Offerings", "Prayer after Communion"}
        for proper in dated:
            with self.subTest(proper=proper["name"]):
                if proper["name"] in own:
                    self.assertTrue(proper["text"])
                else:
                    self.assertEqual(proper["takes_from"], {
                        "mass": "epiphany", "form": day["name"], "proper": proper["name"],
                    })

    def test_holy_wednesday_retains_two_unavailable_source_alternatives(self) -> None:
        mass = self.mass("holy-wednesday")
        self.assertIn("artifact page 194", mass["notes"])
        self.assertIn("n. 259", mass["notes"])
        names = [row["name"] for row in mass["propers"]]
        expected = [
            "Responsorial Psalm", "Gospel Acclamation",
            "Gospel Acclamation (alternative)", "Gospel",
        ]
        for name in expected:
            self.assertEqual(names.count(name), 1)
        psalm_index = names.index("Responsorial Psalm")
        self.assertEqual(names[psalm_index : psalm_index + 4], expected)
        alternatives = [
            self.proper("holy-wednesday", name) for name in expected[1:3]
        ]
        for row, owner, option in zip(
            alternatives, ("holy-monday", "holy-tuesday"), ("monday", "tuesday")
        ):
            with self.subTest(option=option):
                self.assertEqual(row["takes_from"], {
                    "mass": owner, "proper": "Gospel Acclamation",
                    "citation": "OLM 1981 n. 259: nn. 257-258",
                })
                self.assertEqual(set(row), {
                    "name", "takes_from", "ordinary_disposition",
                })
                disposition = row["ordinary_disposition"]
                self.assertEqual(set(disposition), {"kind", "group", "option", "basis"})
                self.assertEqual(
                    {key: disposition[key] for key in ("kind", "group", "option")},
                    {"kind": "alternative", "group": "holy-week-acclamation", "option": option},
                )
                terminal = self.proper(owner, "Gospel Acclamation")
                # Gap campaign 2026-11-14: n. 257's exact public-domain Latin is
                # admitted on the Monday terminal; n. 258 stays unavailable.
                if owner == "holy-monday":
                    self.assertIsInstance(terminal["text"], str)
                else:
                    self.assertEqual(terminal["text_status"]["state"], "unavailable")
                    self.assertNotIn("text", terminal)
                for field in ("verses", "incipit", "translations"):
                    self.assertNotIn(field, terminal)
        self.assertEqual(
            alternatives[0]["ordinary_disposition"]["basis"],
            alternatives[1]["ordinary_disposition"]["basis"],
        )
        self.assertIn("choice-pointer to two targets", mass["notes"])
        self.assertIn("non-cumulative alternatives", mass["notes"])
        self.assertIn("Both bodies remain unavailable", mass["notes"])
        self.assertIn("no choice is made by default", mass["notes"])
        self.assertNotIn("prints a composed text", mass["notes"])


if __name__ == "__main__":
    unittest.main()
