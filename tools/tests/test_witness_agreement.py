"""Two transcriptions of one book are an error detector, and it is now standing.

This repository measured the detector before it built it. Two people read the
same 1861 Cummiskey hand missal out of the same Internet Archive text layer,
independently, and on 2026-07-31 the two readings were compared by hand: they
differed at 45 of the 153 orations both carried, every one of the 38 errors the
site was then serving sat inside those 45, and at the 54 loci where the two
agreed the reading was right 54 times out of 54. Disagreement is very nearly a
detector of error and agreement very nearly a certificate of correctness.

The comparison was then run once, by hand, and the file it corrected went on
changing. When `epiphany-2` was added on 2026-08-01 it brought a ninth divergence
that nobody saw, because nothing re-ran the comparison and nothing was going to.
That is what these rules are for: the comparison is derived on every run, from
the two witnesses attached to each entry, and cannot go stale between passes.

What is deliberately NOT tested here is that the witnesses agree. A gate failing
on disagreement, at a base rate near one in three, would be red the day it landed
and would be silenced rather than answered. The gate is on the UNRECORDED case —
a divergence nobody has answered, and an answer left behind by a correction —
which asks for one sentence per locus and cannot rot in either direction.
"""

from __future__ import annotations

import sys
import copy
import hashlib
import tomllib
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from tools.tests import _source_batch_guards as G

ROOT = Path(__file__).resolve().parents[2]


def load_tool(name: str):
    path = ROOT / "tools" / name
    loader = SourceFileLoader(f"_{name.replace('-', '_')}", str(path))
    spec = spec_from_loader(loader.name, loader)
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    loader.exec_module(module)
    return module


checker = load_tool("check-calendar-masses")
propers = load_tool("mass-propers")

EDITION = "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861"
ARTIFACT = (
    "artifact.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861"
    ".temporal-orations-en"
)
SIDECAR = ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml"
PRE_1955_SIDECAR = (
    ROOT / "src/sources/inventories/roman-pre-1955-proper-translations-v1.toml"
)
CUMMISKEY_TEMPORAL = ROOT / (
    "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions/"
    "philadelphia-1861/artifacts/temporal-orations-en/temporal-orations-en.tsv"
)
CUMMISKEY_AUGUSTINE_DIR = ROOT / (
    "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions/"
    "philadelphia-1861/artifacts/augustine-collect-en"
)
CUMMISKEY_AUGUSTINE_MANIFEST = CUMMISKEY_AUGUSTINE_DIR / "artifact.toml"
CUMMISKEY_AUGUSTINE_PAYLOAD = CUMMISKEY_AUGUSTINE_DIR / "augustine-collect-en.tsv"
CUMMISKEY_PASSAGES = ROOT / (
    "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions/"
    "philadelphia-1861/passages"
)
CUMMISKEY_AUGUSTINE_SLUG = (
    "roman-1962--s-augustini-episcopi-confessoris-ecclesiae-doctoris--"
    "main--collect--all--1"
)
CUMMISKEY_AUGUSTINE_ID_SLUG = (
    "roman-1962-s-augustini-episcopi-confessoris-ecclesiae-doctoris--"
    "main--collect--all--1"
)

LASANCE_SAFE_19 = {
    ("holy-family", "main", "Collect", "all", 1),
    ("holy-family", "main", "Secret", "all", 1),
    ("holy-family", "main", "Postcommunion", "all", 1),
    ("commune-doctorum-pontificis", "main", "Secret", "all", 1),
    ("commune-doctorum-non-pontificis", "main", "Secret", "all", 1),
    ("commune-doctorum-pontificis", "main", "Postcommunion", "all", 1),
    ("comm-s-canuti-regis-martyris", "main", "Collect", "all", 1),
    ("comm-s-canuti-regis-martyris", "main", "Secret", "all", 1),
    ("comm-s-canuti-regis-martyris", "main", "Postcommunion", "all", 1),
    ("commune-summorum-pontificum", "main", "Collect", "all", 1),
    (
        "commune-dedicationis-ecclesiae",
        "main",
        "Collect (In ipso die Dedicationis)",
        "all",
        1,
    ),
    (
        "commune-dedicationis-ecclesiae",
        "main",
        "Secret (Extra ecclesiam ipsam dedicatam)",
        "all",
        1,
    ),
    (
        "commune-dedicationis-ecclesiae",
        "main",
        "Secret (In ipso die Dedicationis)",
        "all",
        1,
    ),
    (
        "commune-dedicationis-ecclesiae",
        "main",
        "Postcommunion (In ipso die Dedicationis)",
        "all",
        1,
    ),
    ("ss-perpetuae-felicitatis-martyrum", "main", "Postcommunion", "all", 1),
    (
        "s-bedae-venerabilis-confessoris-ecclesiae-doctoris",
        "main",
        "Collect",
        "all",
        1,
    ),
    ("comm-s-romani-martyris", "main", "Postcommunion", "all", 1),
    ("s-gregorii-vii-papae-confessoris", "main", "Collect", "all", 1),
    ("s-angelae-mericiae-virginis", "main", "Collect", "all", 1),
}


def reading(source_id: str, text: str) -> dict:
    return {
        "lang": "en",
        "rights": "public-domain",
        "source_id": source_id,
        "text": text,
    }


def entry(*translations: dict, **fields) -> tuple[dict, list[dict]]:
    return dict(fields), list(translations)


class WitnessVerdict(unittest.TestCase):
    """Which propers are compared at all, and on what."""

    def test_one_witness_is_not_agreement(self):
        """A prayer nobody read twice must not be counted as a prayer that held.

        `None` and `False` are different findings and the count depends on it:
        242 entries carry English and 153 were read twice, so folding the other
        89 into the agreeing side would report a 231-of-242 agreement that no
        second reader ever produced.
        """
        self.assertIsNone(checker.witness_verdict([reading(EDITION, "Hear us.")]))

    def test_two_witnesses_reading_alike_agree(self):
        payload = [reading(EDITION, "Hear us."), reading(ARTIFACT, "Hear us.")]
        self.assertIs(checker.witness_verdict(payload), False)

    def test_two_witnesses_reading_differently_disagree(self):
        payload = [reading(EDITION, "Hear us."), reading(ARTIFACT, "Hear us, Lord.")]
        self.assertIs(checker.witness_verdict(payload), True)

    def test_apostrophe_and_dash_are_not_readings(self):
        """The two transcriptions differ on typography in every row that holds it.

        The artifact writes `Thro’.` with U+2019 and the sidecar `Thro'.` with
        the ASCII apostrophe, in 162 rows and 153 respectively. Comparing raw
        bytes would report the convention at nearly every locus and the wording
        at none, which is a detector that has been turned off by being too loud.
        """
        payload = [
            reading(EDITION, "of our sins. Thro'."),
            reading(ARTIFACT, "of our sins. Thro’."),
        ]
        self.assertIs(checker.witness_verdict(payload), False)

    def test_a_comma_is_a_reading(self):
        """Because a comma is what three of the nine live divergences are.

        `may hasten, what is delayed` against `may hasten what is delayed` is an
        entry the page images settled, and a normaliser generous enough to fold
        punctuation would have hidden it along with the apostrophe.
        """
        payload = [
            reading(EDITION, "may hasten, what is delayed"),
            reading(ARTIFACT, "may hasten what is delayed"),
        ]
        self.assertIs(checker.witness_verdict(payload), True)

    def test_a_language_heard_once_from_two_sources_is_not_compared(self):
        """Uniqueness is keyed `(lang, source_id)` and so is the comparison.

        A French translation beside an English one is not a second reading of
        the English, and pooling them would compare two prayers in two languages
        and call the result a divergence.
        """
        payload = [
            reading(EDITION, "Hear us."),
            {"lang": "fr", "rights": "public-domain", "source_id": ARTIFACT, "text": "x"},
        ]
        self.assertIsNone(checker.witness_verdict(payload))


class WitnessGate(unittest.TestCase):
    """What fails, and — as much to the point — what does not."""

    def test_a_recorded_disagreement_is_not_a_problem(self):
        fields, payload = entry(
            reading(EDITION, "adversity Thro'."),
            reading(ARTIFACT, "adversity. Thro'."),
            disagreement="the artifact adds a stop the page does not print",
        )
        problems, verdict = checker.witness_problems("where", fields, payload)
        self.assertIs(verdict, True)
        self.assertEqual(problems, [])

    def test_an_unrecorded_disagreement_fails(self):
        fields, payload = entry(
            reading(EDITION, "adversity Thro'."),
            reading(ARTIFACT, "adversity. Thro'."),
        )
        problems, verdict = checker.witness_problems("where", fields, payload)
        self.assertIs(verdict, True)
        self.assertEqual(len(problems), 1)
        self.assertIn(checker.OVERLAY_DISAGREEMENT, problems[0])

    def test_a_note_outliving_its_disagreement_fails(self):
        """Self-cleaning in the other direction, so it cannot rot into a licence.

        The psalm-numbering ledger beside it works the same way and for the same
        reason: a permission nobody remembers granting outlives the defect it was
        granted for, and then absorbs the next one.
        """
        fields, payload = entry(
            reading(EDITION, "Hear us."),
            reading(ARTIFACT, "Hear us."),
            disagreement="settled on the page in 1861's favour",
        )
        problems, verdict = checker.witness_problems("where", fields, payload)
        self.assertIs(verdict, False)
        self.assertEqual(len(problems), 1)
        self.assertIn("no longer have", problems[0])

    def test_a_note_with_nothing_to_disagree_with_fails(self):
        fields, payload = entry(
            reading(EDITION, "Hear us."),
            disagreement="the artifact reads otherwise",
        )
        problems, verdict = checker.witness_problems("where", fields, payload)
        self.assertIsNone(verdict)
        self.assertEqual(len(problems), 1)

    def test_an_asserted_agreement_must_be_checkable(self):
        """`detector = "sibling-agrees"` was a claim nothing read.

        50 entries carried it, meaning "the other transcription reads this the
        same way", with the other transcription nowhere in the file. Now that it
        is attached the claim is derivable, so asserting it without the second
        reading present is refused rather than believed.
        """
        fields, payload = entry(
            reading(EDITION, "Hear us."),
            detector=checker.SIBLING_AGREES,
        )
        problems, _ = checker.witness_problems("where", fields, payload)
        self.assertEqual(len(problems), 1)
        self.assertIn(checker.SIBLING_AGREES, problems[0])

    def test_an_asserted_agreement_that_is_false_fails(self):
        fields, payload = entry(
            reading(EDITION, "Hear us."),
            reading(ARTIFACT, "Hear us, Lord."),
            detector=checker.SIBLING_AGREES,
            disagreement="settled on the page",
        )
        problems, _ = checker.witness_problems("where", fields, payload)
        self.assertEqual(len(problems), 1)
        self.assertIn("witnesses differ", problems[0])


class PageImageProvenanceGate(unittest.TestCase):
    """A visual collation and its publication basis remain two exact records."""

    def setUp(self):
        import tomllib

        document = tomllib.loads(SIDECAR.read_text(encoding="utf-8"))
        self.document = document
        self.witnesses = {row["id"]: row for row in document["sources"]}
        self.bound = [
            row
            for row in document["entries"]
            if row.get("artifact_id", "").endswith(
                "internet-archive-facsimile-pdf-6cf3c3d0"
            )
        ]

    def test_all_lasance_page_collations_resolve_exactly(self):
        # Checked source acquisitions may add owners. Match the entire live
        # positive partition to its independently accepted fixture first, then
        # require the page-image cohort to be exactly the English Lasance
        # owners, identified independently by translation source rather than
        # the verification-artifact predicate used by setUp.
        document = propers.load_calendar(propers.DEFAULT_ROOT, "roman-1962")
        identity = lambda row: propers.translation_record_identity(row, document)
        entries = {identity(row): row for row in self.document["entries"]}
        self.assertEqual(len(entries), len(self.document["entries"]))
        G.assert_current_english_entries(entries)
        source_id = "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945"
        expected = {key for key, row in entries.items()
                    if any(t.get("source_id") == source_id for t in row["translations"])}
        actual = {identity(row) for row in self.bound}
        self.assertEqual(len(actual), len(self.bound))
        self.assertEqual(actual, expected)
        self.assertTrue(LASANCE_SAFE_19 <= actual)
        for row in self.bound:
            where = f"{row['mass']}/{row['proper']}"
            self.assertEqual(
                checker.overlay_entry_source_problems(where, row, self.witnesses),
                [],
            )

    def test_recovered_tranche_is_exactly_the_safe_nineteen(self):
        recovered = {
            (
                row["mass"],
                row["form_id"],
                row["proper"],
                row["cycle"],
                row["occurrence"],
            )
            for row in self.bound
            if "reverified 2026-08-27" in row.get("collated", "")
        }
        # 2026-12-23: the Secret said outside the dedicated church was read again
        # and leaves out the words the page's own rubric excludes there.
        reread = {("commune-dedicationis-ecclesiae", "main",
                   "Secret (Extra ecclesiam ipsam dedicatam)", "all", 1)}
        self.assertEqual(recovered, LASANCE_SAFE_19 - reread)
        recovered_rows = [
            row
            for row in self.bound
            if "reverified 2026-08-27" in row.get("collated", "")
        ]
        self.assertEqual(len({row["passage_id"] for row in recovered_rows}), 17)
        shared = [
            row
            for row in recovered_rows
            if row["passage_id"].endswith(".common-doctor-secret")
        ]
        self.assertEqual(len(shared), 2)

    def test_historical_insert_refusals_and_separate_current_witnesses(self):
        historical = tomllib.loads(G.historical_text(SIDECAR.relative_to(ROOT).as_posix()))
        old_supreme = [row for row in historical["entries"]
                       if row["mass"] == "commune-summorum-pontificum"
                       and row.get("artifact_id", "").endswith("internet-archive-facsimile-pdf-6cf3c3d0")]
        self.assertEqual([(row["proper"], row["printed_page"]) for row in old_supreme],
                         [("Collect", "1302")])
        supreme = [
            row
            for row in self.bound
            if row["mass"] == "commune-summorum-pontificum"
        ]
        self.assertEqual(
            [(row["proper"], row["printed_page"]) for row in supreme],
            [("Collect", "1302"), ("Secret", "1286-1287"), ("Postcommunion", "1287")],
        )
        historical_unavailable = {(row["mass"], row["proper"], row["reason"]["kind"])
                                  for row in historical["untranslated"]}
        self.assertEqual([], self.document.get("untranslated", []))
        for proper in (
            "Collect (Altera oratio)",
            "Secret",
            "Secret (Altera secreta)",
            "Postcommunion",
            "Postcommunion (Altera postcommunio)",
        ):
            self.assertIn(
                ("commune-summorum-pontificum", proper, "rights-withheld"),
                historical_unavailable,
            )
            if proper not in {"Secret", "Postcommunion"}:
                # English since, made by this project. The withheld insert is
                # still not its source.
                own, = [row for row in self.document["entries"]
                        if (row["mass"], row["proper"]) == ("commune-summorum-pontificum", proper)]
                self.assertEqual({"project-created"}, {t["rights"] for t in own["translations"]})
                self.assertNotIn("artifact_id", own)
                propers.validate_study_translation_binding(own, "roman-1962", propers.DEFAULT_ROOT, SIDECAR)
        self.assertIn(
            ("s-ioannis-mariae-vianney-confessoris", "Collect", "witness-gap"),
            historical_unavailable,
        )
        # These later witnesses use ordinary Lasance pages, never the excluded
        # lettered insert. Their complete publication joins remain mandatory.
        hashes = {"Secret": "ade3795a41a53771bb17b5f259548f24e444f9f7d3446ac9b7978481138cbaae",
                  "Postcommunion": "17708c81cefb954dbe3d980b8daf0583083ee9b1e039547a6f434a3f51a509c2"}
        for row in supreme:
            if row["proper"] not in hashes:
                continue
            self.assertEqual(row["publication_artifact_id"],
                "artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.pontiff-two-en-20261029-dc95b61f")
            self.assertEqual(hashlib.sha256(row["translations"][0]["text"].encode()).hexdigest(), hashes[row["proper"]])
            propers.validate_translation_publication_binding(
                row, propers.DEFAULT_ROOT, SIDECAR, self.witnesses)
            changed = copy.deepcopy(row)
            changed["translations"][0]["text"] += " Amen."
            with self.assertRaises(ValueError):
                propers.validate_translation_publication_binding(
                    changed, propers.DEFAULT_ROOT, SIDECAR, self.witnesses)
        vianney = next(row for row in self.document["entries"]
                       if row["mass"] == "s-ioannis-mariae-vianney-confessoris" and row["proper"] == "Collect")
        self.assertEqual(vianney["translations"][0]["rights"], "project-created")
        self.assertEqual(hashlib.sha256(vianney["translations"][0]["text"].encode()).hexdigest(),
                         "91deab7c4d6de7a0dfc1f6f8673f1f4222ca3c63145d356de7ab0fc4d0297090")
        propers.validate_study_translation_binding(vianney, "roman-1962", propers.DEFAULT_ROOT, SIDECAR)

    def test_safe_nineteen_inherit_into_pre_1955_without_suppression(self):
        import tomllib

        child = tomllib.loads(PRE_1955_SIDECAR.read_text(encoding="utf-8"))
        suppressed = {
            (
                row["mass"],
                row["form_id"],
                row["proper"],
                row["cycle"],
                row["occurrence"],
            )
            for row in child["inherited_inapplicable"]
        }
        self.assertTrue(LASANCE_SAFE_19.isdisjoint(suppressed))
        overlay, _untranslated, stale, _witnesses = propers.translation_overlay(
            "roman-pre-1955"
        )
        self.assertEqual(stale, [])
        self.assertTrue(LASANCE_SAFE_19.issubset(set(overlay)))

    def test_a_starting_leaf_cannot_hide_a_missing_second_leaf(self):
        row = copy.deepcopy(
            next(
                row
                for row in self.bound
                if row["mass"].startswith("s-cyrilli")
                and row["proper"] == "Secret"
            )
        )
        row["ia_leaf_range"] = [912, 912]
        problems = checker.overlay_entry_source_problems(
            "Cyril/Secret", row, self.witnesses
        )
        self.assertTrue(any("artifact_page_ranges" in problem for problem in problems))

    def test_unresolved_page_images_cannot_become_the_rights_artifact(self):
        witnesses = copy.deepcopy(self.witnesses)
        witnesses["lasance-1945"]["artifact_id"] = self.bound[0]["artifact_id"]
        problems = checker.overlay_entry_source_problems(
            "Lasance", self.bound[0], witnesses
        )
        self.assertTrue(any("tracked public-domain artifact" in p for p in problems))


class PublicWitnessCautions(unittest.TestCase):
    """Public witness context retains qualifications, not source-study pins."""

    def test_private_comparison_controller_notes_are_not_public_cautions(self):
        for source_id in (
            "passage.catholic-church.missale-romanum.vatican-typica-1970.example",
            "passage.catholic-church.missale-romanum.vatican-typica-tertia-2002.example",
            "passage.synthetic.protected-controller",
        ):
            with self.subTest(source_id=source_id):
                note = "Historical comparison evidence. Comparison controllers: " + source_id + "."
                self.assertIsNone(propers.public_witness_caution(note))
                self.assertIsNone(propers.public_witness_caution(note.lower()))

    def test_neutral_witness_qualifications_remain_literal(self):
        for caution in (
            "Historical antecedent English for study; not approved contemporary English.",
            "The historical conclusion differs; correspondence to the 2008 reimpressio remains unresolved.",
            "Comparison of the received prayers supplies no whole-prayer identity.",
        ):
            self.assertEqual(propers.public_witness_caution(caution), caution)
        self.assertIsNone(propers.public_witness_caution("ICEL private permission record"))
        self.assertIsNone(propers.public_witness_caution(
            "International Commission on English in the Liturgy private evidence"))

    def test_easter_vigil_exports_neutral_context_and_preserves_source_notes(self):
        names = {"Prayer after the First Reading (alternative)",
                 "Prayer after the Fifth Reading", "Prayer after the Sixth Reading"}
        path = ROOT / "src/sources/inventories/postconciliar-proper-translations-v1.toml"
        raw = path.read_bytes()
        ledger = tomllib.loads(raw.decode())
        rows = [row for row in ledger["entries"]
                if row["mass"] == "easter-vigil" and row["proper"] in names]
        self.assertEqual({row["proper"] for row in rows}, names)
        self.assertEqual(len(rows), 3)
        notes = {row["proper"]: row["witness_note"] for row in rows}
        self.assertTrue(all("Comparison controllers:" in note for note in notes.values()))
        witnesses = {row["id"]: row for row in ledger["sources"]}
        structure = propers.calendar_structure(propers.DEFAULT_ROOT, "postconciliar", propers.book_tokens())
        mass = next(row for row in structure["masses"] if row["key"] == "easter-vigil")
        for entry in rows:
            with self.subTest(proper=entry["proper"]):
                proper = next(row for row in mass["propers"] if row["name"] == entry["proper"])
                expected = [row for row in entry["translations"] if row["lang"] == "en"]
                actual = [row for row in proper["translations"] if row["lang"] == "en"]
                self.assertEqual(len(actual), 1)
                self.assertEqual([(row["text"], row["source_id"], row["rights"]) for row in actual],
                                 [(row["text"], row["source_id"], row["rights"]) for row in expected])
                caution = actual[0]["caution"]
                self.assertEqual(caution, witnesses[entry["witness"]]["caution"].strip())
                self.assertIn("not approved contemporary English", caution)
                self.assertIn("2008 correspondence remains unresolved", caution)
                self.assertNotIn("Comparison controllers:", caution)
                self.assertNotIn("passage.catholic-church.missale-romanum.vatican-", caution)
                self.assertEqual(entry["witness_note"], notes[entry["proper"]])
        self.assertEqual(path.read_bytes(), raw)


class TheCorpusItself(unittest.TestCase):
    """The rules above, against the file they were written for."""

    def test_st_augustine_collect_reads_from_lasance_and_keeps_the_1861_row(self):
        # 2026-12-23: the 1861 book prints "thy conf. and bp." and "Thro’.", so the
        # reader takes Lasance 1945. The 1861 artifact and passages stay as history.
        document = tomllib.loads(SIDECAR.read_text(encoding="utf-8"))
        witnesses = {row["id"]: row for row in document["sources"]}
        rows = [
            row
            for row in document["entries"]
            if row["mass"]
            == "s-augustini-episcopi-confessoris-ecclesiae-doctoris"
            and row["form_id"] == "main"
            and row["proper"] == "Collect"
            and row["cycle"] == "all"
            and row["occurrence"] == 1
        ]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["witness"], "lasance-1945")
        self.assertEqual(row["printed_page"], "1177")
        self.assertEqual(row["ia_leaf_range"], [1171, 1171])
        self.assertEqual(
            checker.overlay_entry_source_problems(
                "St Augustine/Collect", row, witnesses
            ),
            [],
        )

        verify_id = (
            "passage.eugene-cummiskey.roman-missal-english-laity."
            "philadelphia-1861.verify-" + CUMMISKEY_AUGUSTINE_ID_SLUG
        )
        publish_id = (
            "passage.eugene-cummiskey.roman-missal-english-laity."
            "philadelphia-1861.publish-" + CUMMISKEY_AUGUSTINE_ID_SLUG
        )
        artifact_id = (
            "artifact.eugene-cummiskey.roman-missal-english-laity."
            "philadelphia-1861.augustine-collect-en"
        )
        current = "francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945"
        slug = (
            "s-augustini-episcopi-confessoris-ecclesiae-doctoris--main--collect--all--1"
        )
        self.assertEqual(
            row["passage_id"],
            f"passage.{current}.proper-corrections-en-20261223-verify-{slug}",
        )
        self.assertEqual(
            row["publication_artifact_id"],
            f"artifact.{current}.proper-corrections-en-20261223",
        )
        self.assertEqual(
            row["publication_passage_id"],
            f"passage.{current}.proper-corrections-en-20261223-publish-{slug}",
        )

        manifest = tomllib.loads(
            CUMMISKEY_AUGUSTINE_MANIFEST.read_text(encoding="utf-8")
        )
        verify = tomllib.loads(
            (CUMMISKEY_PASSAGES / f"verify--{CUMMISKEY_AUGUSTINE_SLUG}.toml")
            .read_text(encoding="utf-8")
        )
        publish = tomllib.loads(
            (CUMMISKEY_PASSAGES / f"publish--{CUMMISKEY_AUGUSTINE_SLUG}.toml")
            .read_text(encoding="utf-8")
        )
        payload = CUMMISKEY_AUGUSTINE_PAYLOAD.read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        self.assertEqual(
            digest,
            "fceb029190e1f7a651a095cc808e758ab0fe9da08dad67f9c1c6eab32346b47c",
        )
        self.assertEqual(manifest["id"], artifact_id)
        self.assertEqual(manifest["sha256"], digest)
        self.assertEqual(manifest["byte_size"], len(payload))
        self.assertEqual(verify["id"], verify_id)
        self.assertEqual(verify["artifact_page_ranges"], [[661, 661]])
        self.assertEqual(publish["id"], publish_id)
        self.assertEqual(publish["physical_line_ranges"], [[2, 2]])

        expected = (
            "Give ear, O Lord, to our prayers, and by the intercession of "
            "blessed Augustin, thy conf. and bp. favourably bestow the effects "
            "of thy accustomed mercy on us, to whom thou hast given reason to "
            "trust in thy goodness. Thro’."
        )
        reading = row["translations"][0]
        self.assertEqual(
            (reading["lang"], reading["rights"], reading["source_id"]),
            ("en", "public-domain", f"edition.{current}"),
        )
        self.assertIn("Thy confessor and bishop,", reading["text"])
        self.assertTrue(reading["text"].endswith("Through our Lord."))
        self.assertEqual(
            payload.decode("utf-8").splitlines()[1].split("\t")[-1], expected
        )
        for label in (
            "XXVIII. St. AUGUSTIN, bp. c. D.",
            "All as in Mass XII. p. 485, except",
            "COLLECT. Adesto.—",
        ):
            self.assertIn(label, verify["notes"])

    def test_leaf_n114_uses_its_visible_printed_page(self):
        import csv

        with CUMMISKEY_TEMPORAL.open(encoding="utf-8") as handle:
            rows = [
                row
                for row in csv.DictReader(handle, delimiter="\t")
                if row["ia_leaf"] == "114"
            ]

        self.assertEqual(len(rows), 3)
        self.assertEqual({row["printed_page"] for row in rows}, {"101"})

    def test_the_sidecar_is_read_twice_and_reports_both_halves(self):
        """Agreement is a finding, not the absence of one.

        It is reported whether or not anything is wrong, because it is the
        strongest evidence this corpus holds and a channel carrying only faults
        would throw it away.
        """
        problems, witnessed = checker.overlay_problems(
            [ROOT / "src/sources/calendars/roman-1962/propers.yaml"]
        )
        self.assertEqual(problems, [])
        self.assertEqual(len(witnessed), 1)
        row = witnessed[0]
        self.assertEqual(row["source"], SIDECAR.relative_to(ROOT).as_posix())
        self.assertEqual(row["read_twice"], row["agree"] + row["disagree"])
        self.assertGreater(row["agree"], row["disagree"])
        # Every divergence is named, so a reader of `--json` gets the loci and
        # not only the figure.
        self.assertEqual(len(row["loci"]), row["disagree"])
        self.assertEqual(row["loci"], sorted(row["loci"]))

    def test_the_second_witness_is_registered_and_attested(self):
        """A book quoted into a calendar says which state of the rite it prints.

        The transcription is the same 1861 printing as the edition row, so it is
        held to the same act and the same strength; a transcription attests what
        the printing it transcribes attests and not one thing more.
        """
        import tomllib

        document = tomllib.loads(SIDECAR.read_text(encoding="utf-8"))
        rows = {row["id"]: row for row in document["sources"]}
        self.assertIn("cummiskey-1861-transcription", rows)
        printing = rows["cummiskey-1861"]
        transcription = rows["cummiskey-1861-transcription"]
        self.assertEqual(transcription["source_id"], ARTIFACT)
        for field in checker.OVERLAY_ATTESTS_FIELDS:
            self.assertTrue(str(transcription.get(field) or "").strip())
        for field in (checker.OVERLAY_ATTESTS, checker.OVERLAY_ATTESTS_KIND):
            self.assertEqual(transcription[field], printing[field])

    def test_the_unbound_second_witness_is_quarantined_verbatim(self):
        """The unbound historical artifact remains evidence, not a serving basis.

        Identical wording may be recovered only through an exact target,
        page-image passage and independent tracked publication binding.
        """
        import csv
        import tomllib

        artifact = ROOT / (
            "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions"
            "/philadelphia-1861/artifacts/temporal-orations-en/temporal-orations-en.tsv"
        )
        with artifact.open(encoding="utf-8") as handle:
            printed = {
                (row["formulary"], row["oration"]): row["english"]
                for row in csv.DictReader(handle, delimiter="\t")
            }
        document = tomllib.loads(SIDECAR.read_text(encoding="utf-8"))
        carried = [
            translation["text"].strip()
            for row in document["entries"]
            for translation in row["translations"]
            if translation.get("source_id") == ARTIFACT
        ]
        self.assertEqual(carried, [])
        wording = {text.strip() for text in printed.values()}
        recovered = [
            row
            for row in document["entries"]
            if any(
                translation["text"].strip() in wording
                for translation in row["translations"]
            )
        ]
        # A later independent binding may recover identical wording without
        # turning this unbound derivative into a serving basis. Every such row
        # belongs to the exact accepted positive partition and must validate
        # its own publication chain; retain the original October recovery as
        # an independently pinned sample.
        calendar = propers.load_calendar(propers.DEFAULT_ROOT, "roman-1962")
        current = {propers.translation_record_identity(row, calendar): row
                   for row in document["entries"]}
        G.assert_current_english_entries(current)
        for row in recovered:
            self.assertNotEqual(row["publication_artifact_id"], ARTIFACT)
            self.assertNotEqual(row["artifact_id"], ARTIFACT)
            propers.validate_translation_publication_binding(row, propers.DEFAULT_ROOT, SIDECAR)
        sample = [row for row in recovered
                  if (row["mass"], row["proper"]) == ("pentecost-15", "Secret")]
        self.assertEqual(len(sample), 1)
        for row in sample:
            self.assertEqual(row["artifact_id"], ARTIFACT.rsplit(".", 1)[0] + ".ia-scan-pdf")
            self.assertEqual(row["ia_leaf_range"], [437, 437])
            self.assertEqual(
                row["publication_artifact_id"],
                ARTIFACT.rsplit(".", 1)[0] + ".roman-1962-pentecost-13-15-en",
            )
            self.assertNotEqual(row["publication_artifact_id"], ARTIFACT)
            propers.validate_translation_publication_binding(
                row, propers.DEFAULT_ROOT, SIDECAR
            )
        unavailable = [
            row
            for row in document.get("untranslated", [])
            if row.get("reason") == {"kind": "no-exemplar"}
            and EDITION in row.get("note", "")
        ]
        # Replay the exact historical lead cohort. Accepted positive owners
        # may leave it; every owner still in the accepted absence partition
        # must retain its exact typed row and quarantined source note.
        old = tomllib.loads(G.historical_text(SIDECAR.relative_to(ROOT).as_posix()))
        identity = lambda row: G.canonical(propers.translation_record_identity(row, calendar))
        historical_leads = {identity(row) for row in old["untranslated"]
                            if row.get("reason") == {"kind": "no-exemplar"}
                            and EDITION in row.get("note", "")}
        accepted = G.fixture()
        self.assertLessEqual(historical_leads,
                             set(accepted["roman_current_english_positive"])
                             | set(accepted["roman_current_english_absence"]))
        actual = {identity(row): G.digest(G.canonical(row)) for row in unavailable}
        self.assertEqual(len(actual), len(unavailable))
        expected = {key: value for key, value in accepted["roman_current_english_absence"].items()
                    if key in historical_leads}
        self.assertEqual(actual, expected)
        self.assertTrue(all("text" not in row for row in unavailable))

    def test_holy_week_is_outside_the_second_witness(self):
        """Historical page collations and later study sources remain separate.

        The artifact excludes Palm Sunday, the rest of Holy Week and the Easter
        Vigil by its own record. Replay the original page-image obligations;
        later independently sourced studies do not become this second reading
        or borrow its detector verdict.
        """
        import tomllib

        document = tomllib.loads(SIDECAR.read_text(encoding="utf-8"))
        holy_week = {"palm-sunday", "mass-of-the-lords-supper", "good-friday", "easter-vigil"}
        historical = tomllib.loads(G.historical_text(SIDECAR.relative_to(ROOT).as_posix()))
        for row in historical["entries"]:
            if row["mass"] not in holy_week:
                continue
            sources = {t.get("source_id") for t in row["translations"]}
            self.assertNotIn(ARTIFACT, sources)
            self.assertTrue(str(row.get("collated") or "").strip(), row["mass"])
        context = propers.study_translation_source_context("roman-1962", propers.DEFAULT_ROOT)
        for row in document["entries"]:
            if row["mass"] not in holy_week:
                continue
            self.assertNotIn(ARTIFACT, {t.get("source_id") for t in row["translations"]})
            if row.get("collated"):
                self.assertTrue(str(row["collated"]).strip())
            else:
                # A study text may name the review that read it, and then truly.
                if "translation_review" in row:
                    self.assertTrue((ROOT / row["translation_review"]).is_file(), row["translation_review"])
                self.assertTrue(all(t["rights"] == "project-created" for t in row["translations"]))
                propers.validate_study_translation_binding(
                    row, "roman-1962", propers.DEFAULT_ROOT, SIDECAR, context=context)


if __name__ == "__main__":
    unittest.main()
