#!/usr/bin/env python3
"""The proper chronology publication projection is complete and stable."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools" / "proper-chronology"
sys.path.insert(0, str(ROOT / "scripts"))

import _chronology as corpus  # noqa: E402
import _proper_chronology as chronology  # noqa: E402

COLLECTION = "liturgy/roman-rite/1962/propers"
FIFTEENTH = f"{COLLECTION}/temporal/55-fifteenth-after-pentecost"
FOURTEENTH = f"{COLLECTION}/temporal/54-fourteenth-after-pentecost"
SIXTEENTH = f"{COLLECTION}/temporal/56-sixteenth-after-pentecost"
TWENTIETH = f"{COLLECTION}/temporal/60-twentieth-after-pentecost"


def legacy_dossier(*arguments, **keywords):
    """The leaf's dossier with the presentation-free element projection.

    Every proper prints orientation-v3 since the generated date page
    (2026-11-04); these tests hold the element-level annotation projection,
    which is generated beside the rows, to its own contract."""
    return chronology.dossier(*arguments, **keywords)._replace(presentation="")
TRINITY = f"{COLLECTION}/temporal/39-trinity-sunday"
EIGHTH = f"{COLLECTION}/temporal/48-eighth-after-pentecost"
NINTH = f"{COLLECTION}/temporal/49-ninth-after-pentecost"
NATIVITY_OCTAVE = f"{COLLECTION}/temporal/07-sunday-within-octave-of-nativity"


class AnnotationProjectionTests(unittest.TestCase):
    def run_command(
        self, command: str, *arguments: str
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(TOOL), command, *arguments],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def run_tool(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return self.run_command("annotations", *arguments)

    def payload(self, document: str = FIFTEENTH) -> dict:
        done = self.run_tool("--document", document, "--format", "json")
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_proper_55_is_grouped_without_collapsing_its_candidates(self) -> None:
        payload = self.payload()
        by_key = {element["key"]: element for element in payload["elements"]}
        dossier = legacy_dossier(FIFTEENTH)

        self.assertEqual(len(by_key), 7)
        composition = next(group for group in by_key["introit"]["groups"]
                           if group["relation"] == "composition")
        self.assertEqual(composition["status"], "preferred")
        self.assertEqual(
            composition["claims"][0]["display_label"],
            "Before c. 165 B.C.",
        )

        epistle = by_key["epistle"]["groups"]
        self.assertEqual([group["relation"] for group in epistle],
                         ["composition"])
        self.assertIn(epistle[0]["status"], ("preferred", "disputed"))

        projected = [
            claim
            for element in payload["elements"]
            for group in element["groups"]
            for claim in group["claims"]
        ]
        source = [
            claim
            for element in dossier.elements
            for claim in element.publication_claims
        ]
        self.assertEqual(
            sorted((claim["relation"], claim["subject"], claim["label"],
                    claim["disposition"], claim["profile"])
                   for claim in projected),
            sorted((claim.relation, claim.subject, claim.label, claim.disposition)
                   + (claim.profile,) for claim in source),
        )
        disputed = [
            claim for claim in projected if claim["disposition"] == "disputed"
        ]
        self.assertGreaterEqual(len(disputed), 4)
        self.assertIn("(1 and 2 Corinthians; Galatians), 56",
                      {claim["label"] for claim in projected})

    def test_ecce_advenit_queries_and_displays_the_verse_of_the_petition(self) -> None:
        # The Missal numbers the petition verse 1; the Clementine counts the
        # inscription alone as 1. Since 2026-12-23 the calendar itself names the
        # verse whose words are sung, so the display and the query agree on 2.
        for slug in ("10-epiphany-of-the-lord", "12-baptism-of-the-lord"):
            for locale in ("", "es-us/"):
                with self.subTest(slug=slug, locale=locale):
                    doc = f"liturgy/roman-rite/1962/{locale}propers/temporal/{slug}"
                    found = chronology.dossier(doc, provider="gpt")
                    introit = found.element("introit")
                    self.assertIn("Psalms 71:2", introit.refs)
                    self.assertNotIn("Psalms 71:1", introit.refs)
                    self.assertIn("Ps.71.2", introit.loci)
                    self.assertNotIn("Ps.71.1", introit.loci)
                    rows = [row for row in chronology.orientation_rows(found, chronology.ORIENTATION_V4)
                            if any("Ps.71.2" in p.loci for p in row.passages)]
                    self.assertTrue(rows)
                    for row in rows:
                        self.assertIn("Introit: Ps. 71:2 (Vg.; Heb. 72)", row.passage_display)
                    self.assertEqual(found.element("offertory").loci, ("Ps.71.10", "Ps.71.11"))

    def test_nativity_keeps_the_three_masses_distinct_in_both_languages(self) -> None:
        expected = {
            "night-gospel": ("Luke 2:1-14",),
            "dawn-gospel": ("Luke 2:15-20",),
            "day-gospel": ("John 1:1-14",),
        }
        for locale in ("", "es-us/"):
            with self.subTest(locale=locale):
                document = f"liturgy/roman-rite/1962/{locale}propers/temporal/06-nativity-of-the-lord"
                dossier = chronology.dossier(document, provider="gpt")
                keys = [e.key for e in dossier.elements]
                self.assertEqual(len(set(keys)), 33)
                self.assertEqual([k.split("-")[0] for k in keys],
                                 ["night"] * 10 + ["dawn"] * 13 + ["day"] * 10)
                self.assertEqual([k for k in keys if k.endswith("-st-anastasia")],
                                 ["dawn-collect-st-anastasia", "dawn-secret-st-anastasia",
                                  "dawn-postcommunion-st-anastasia"])
                self.assertEqual({k: dossier.element(k).refs for k in expected}, expected)
                rows = chronology.orientation_rows(dossier, chronology.ORIENTATION_V4)
                events = {p.element_key for row in rows if row.group.relation == "narrated-event"
                          for p in row.passages}
                self.assertTrue(expected.keys() <= events)

    def test_nativity_rejects_wrong_order_and_unidentified_forms(self) -> None:
        from unittest import mock

        document = f"{COLLECTION}/temporal/06-nativity-of-the-lord"
        key, mass = chronology.mass_of(document)
        forms = mass["forms"]
        for invalid in (forms[::-1], forms[:-1], [*forms, forms[-1]]):
            with self.subTest(count=len(invalid)), mock.patch.object(
                chronology, "mass_of", return_value=(key, dict(mass, forms=invalid))
            ):
                with self.assertRaisesRegex(chronology.ChronologyWiringError, "night, dawn and day"):
                    chronology.appointed(document)
        with mock.patch.object(chronology._calendars, "resolve_propers",
                               return_value=([("Unknown", {"name": "Gospel"}, None)], [])):
            with self.assertRaisesRegex(chronology.ChronologyWiringError, "unknown form"):
                chronology.appointed(document)

    def test_gospel_has_a_narrated_event_group(self) -> None:
        payload = self.payload()
        gospel = next(
            element for element in payload["elements"]
            if element["key"] == "gospel"
        )
        self.assertEqual(
            [group["relation"] for group in gospel["groups"]],
            ["narrated-event", "composition"],
        )

    def test_gospel_without_an_event_gets_an_explicit_gap(self) -> None:
        dossier = legacy_dossier(FIFTEENTH)
        gospel = dossier.element("gospel")
        self.assertIsNotNone(gospel)
        composition = tuple(
            claim
            for claim in gospel.publication_claims
            if claim.relation == "composition"
        )
        without_event = chronology.Dossier(
            document=dossier.document,
            calendar=dossier.calendar,
            mass=dossier.mass,
            system=dossier.system,
            profile=dossier.profile,
            state=dossier.state,
            reason=dossier.reason,
            elements=(
                gospel._replace(
                    claims=composition,
                    publication_claims=composition,
                ),
            ),
        )
        projected = chronology.annotations(without_event).elements[0]
        event = next(group for group in projected.groups
                     if group.relation == "narrated-event")
        self.assertEqual(event.relation, "narrated-event")
        self.assertEqual(event.status, "research-pending")
        self.assertEqual(event.claims, ())
        self.assertIn("no event date", event.reason)
        self.assertIn(
            r"\textbf{Event} -- No narrated-event date in the chronology corpus.",
            chronology.render_annotations_tex(chronology.annotations(without_event)),
        )
        compared = without_event._replace(comparison_dependencies=(("selection", "digest"),))
        self.assertIn(
            r"\textbf{Event} -- Narrated event date unresolved.",
            chronology.render_annotations_tex(chronology.annotations(compared)),
        )

    def test_partial_locus_gospel_event_is_a_nonuniform_gap(self) -> None:
        payload = self.payload(NATIVITY_OCTAVE)
        gospel = next(
            element for element in payload["elements"]
            if element["key"] == "gospel"
        )
        event = next(
            group for group in gospel["groups"]
            if group["relation"] == "narrated-event"
        )
        self.assertEqual(event["status"], chronology.NONUNIFORM)
        self.assertEqual(event["claims"], [])
        self.assertIn(
            "No single narrated-event assertion applies across every cited locus",
            event["reason"],
        )
        rendered = self.run_tool(
            "--document", NATIVITY_OCTAVE, "--format", "text"
        )
        self.assertEqual(rendered.returncode, 0, rendered.stderr)
        self.assertIn(
            "Event -- No single narrated-event assertion applies across every "
            "cited locus.",
            rendered.stdout,
        )
        self.assertNotIn("No narrated-event date in the chronology corpus",
                         rendered.stdout)

    def test_source_and_display_labels_remain_distinct(self) -> None:
        payload = self.payload()
        gospel = next(
            element for element in payload["elements"]
            if element["key"] == "gospel"
        )
        relative = next(
            claim for group in gospel["groups"] for claim in group["claims"]
            if claim["precision"] == "relative"
        )
        self.assertEqual(relative["label"],
                         "Evangelium Lucae praecessisse librum Actuum Apostolorum")
        self.assertEqual(relative["display_label"], relative["label"])
        approximate = next(
            claim for group in gospel["groups"] for claim in group["claims"]
            if claim["label"] == "About the year 70"
        )
        self.assertEqual(approximate["display_label"], "c. A.D. 70")
        self.assertEqual(relative["date"],
                         "before the Acts of the Apostles, and therefore before "
                         "the end of the Roman imprisonment, and not as late as "
                         "the destruction of Jerusalem")
        self.assertEqual(relative["profile"], "catholic-traditional-v1")
        text = chronology.render_annotations_text(chronology.annotations(legacy_dossier(FIFTEENTH)))
        self.assertIn(
            "Evangelium Lucae praecessisse librum Actuum Apostolorum.",
            text,
        )
        self.assertNotIn("Actuum…", text)

    def test_recent_propers_foreground_only_supported_traditional_attributions(self) -> None:
        expected = {
            FOURTEENTH: {"alleluia", "offertory"},
            FIFTEENTH: {"introit", "alleluia", "offertory"},
            SIXTEENTH: {"introit", "alleluia", "offertory", "communion"},
        }
        for document, appointed in expected.items():
            with self.subTest(document=document):
                dossier = chronology.dossier(document)
                projection = chronology.annotations(dossier)
                found = set()
                for element in projection.elements:
                    attributions = [g for g in element.groups
                                    if g.relation == "traditional-attribution"]
                    if not attributions:
                        continue
                    found.add(element.key)
                    self.assertEqual(element.groups[0], attributions[0])
                    claim = attributions[0].claims[0]
                    self.assertEqual(
                        chronology._group_display(attributions[0]),
                        "Traditional attribution -- disputed: David (reign in "
                        "the usual chronology), B.C. 1055–1015.",
                    )
                    self.assertEqual(claim.profile, "catholic-traditional-v1")
                    self.assertEqual(claim.label, "reigned from 1055 to 1015 B.C.")
                    self.assertTrue(claim.sources)
                    composition = next(g for g in element.groups
                                       if g.relation == "composition")
                    self.assertEqual(chronology._group_display(composition),
                                     "Composition: Before c. 165 B.C.")
                    self.assertEqual(composition.claims[0].precision, "boundary")
                    self.assertEqual(composition.claims[0].profile,
                                     "catholic-critical-v1")
                    self.assertIn("there is no sure way of dating any Psalm",
                                  composition.claims[0].label)
                self.assertEqual(found, appointed)

                # The ordering has no license to hide any source claim.
                for element in projection.elements:
                    source = dossier.element(element.key).publication_claims
                    projected = [claim for group in element.groups
                                 for claim in group.claims]
                    self.assertCountEqual(
                        [(c.relation, c.subject, c.label, c.profile, c.disposition)
                         for c in projected],
                        [(c.relation, c.subject, c.label, c.profile, c.disposition)
                         for c in source],
                    )

    def test_attribution_keeps_setting_and_prophecy_in_their_own_display_groups(self) -> None:
        fourteen = chronology.annotations(chronology.dossier(FOURTEENTH))
        offertory = next(e for e in fourteen.elements if e.key == "offertory")
        self.assertEqual(
            [group.relation for group in offertory.groups],
            ["traditional-attribution", "superscription-setting", "composition"],
        )
        sixteen = chronology.annotations(chronology.dossier(SIXTEENTH))
        alleluia = next(e for e in sixteen.elements if e.key == "alleluia")
        self.assertEqual(
            [group.relation for group in alleluia.groups],
            ["traditional-attribution", "historical-setting", "composition",
             "prophetic-referent"],
        )
        communion = next(e for e in sixteen.elements if e.key == "communion")
        self.assertEqual(
            [group.relation for group in communion.groups],
            ["traditional-attribution", "superscription-setting",
             "historical-setting", "composition"],
        )

    def test_multiple_attributed_figures_are_not_flattened_into_alternative_dates(self) -> None:
        dossier = legacy_dossier(FIFTEENTH)
        introit = dossier.element("introit")
        david = next(c for c in introit.publication_claims
                     if c.relation == "traditional-attribution")
        other = david._replace(subject="fixture.other-author",
                               title="Another attributed figure",
                               disposition="preferred")
        element = introit._replace(publication_claims=(david, other))
        projection = chronology.annotations(dossier._replace(elements=(element,)))
        groups = tuple(g for g in projection.elements[0].groups if g.claims)
        self.assertEqual(len(groups), 2)
        self.assertEqual({group.status for group in groups}, {"preferred", "disputed"})
        self.assertEqual({len(group.claims) for group in groups}, {1})
        rendered = chronology.render_annotations_text(projection)
        self.assertIn("Traditional attribution: Another attributed figure", rendered)
        self.assertIn("Traditional attribution -- disputed: David", rendered)
        self.assertNotIn("alternatives", rendered)

    def test_attribution_only_is_preserved_through_publication_intersection(self) -> None:
        dossier = legacy_dossier(FIFTEENTH, profile="catholic-traditional-v1")
        introit = dossier.element("introit")
        self.assertEqual(introit.status, "attribution-only")
        self.assertEqual(introit.publication_status, "attribution-only")
        projection = chronology.annotations(dossier)
        rendered = next(e for e in projection.elements if e.key == "introit")
        self.assertEqual(rendered.status, "attribution-only")
        self.assertEqual([g.relation for g in rendered.groups],
                         ["traditional-attribution", "historical-setting"])
        self.assertFalse(rendered.groups[1].claims)

    def test_twentieth_psalms_expose_traditional_context_and_occasion_limits(self) -> None:
        dossier = legacy_dossier(TWENTIETH)
        projection = chronology.annotations(dossier)
        by_key = {element.key: element for element in projection.elements}
        for key in ("gradual", "alleluia", "communion"):
            groups = by_key[key].groups
            self.assertEqual([g.relation for g in groups], [
                "traditional-attribution", "historical-setting", "composition",
            ])
            self.assertEqual(groups[0].claims[0].profile, "catholic-traditional-v1")
            self.assertEqual(groups[1].status, "research-pending")
            self.assertEqual(groups[1].claims, ())
            self.assertEqual(groups[2].claims[0].profile, "catholic-critical-v1")
        # The mixed Daniel/Psalm Introit cannot borrow a common occasion from
        # Daniel, or spread David's reference era from the Psalm to Daniel.
        self.assertEqual(by_key["introit"].groups[0].status, chronology.NONUNIFORM)
        self.assertTrue(all(not g.claims for g in by_key["introit"].groups))
        offertory = by_key["offertory"]
        scenes = [g for g in offertory.groups if g.relation == "historical-setting"]
        self.assertEqual(len(scenes), 2)
        self.assertEqual({c.precision for g in scenes for c in g.claims},
                         {"boundary", "duration"})
        boundary = next(c for g in scenes for c in g.claims
                        if c.precision == "boundary")
        self.assertIn("after Jerusalem's destruction", boundary.display_label)
        self.assertTrue(boundary.display_label.endswith(" (derived)"))
        self.assertEqual(boundary.label,
                         "For the time of Jeremias, and the captivity of Babylon")
        rendered = chronology.render_annotations_text(projection)
        tex = chronology.render_annotations_tex(projection)
        for subject in ("The Babylonian captives' lament",
                        "The seventy years of servitude to Babylon"):
            self.assertIn(subject, rendered)
            self.assertIn(chronology.tex_escape(subject), tex)
        self.assertIn("Occasion date unresolved", rendered)
        # The anchor's dates are separate context, never dates of the lament.
        context = next(g for g in offertory.groups if g.anchor_context)
        self.assertIn("A.M. 3416", chronology._group_display(context))
        self.assertTrue(all("A.M. 3416" not in chronology._group_display(g)
                            for g in offertory.groups if not g.anchor_context))
        self.assertIn("not to the passage or its composition", rendered)
        self.assertIn(r"\chronologyannotationanchorgroup", tex)

    def test_single_event_subject_is_visible_even_without_competing_subjects(self) -> None:
        projection = chronology.annotations(legacy_dossier(FIFTEENTH))
        gospel = next(e for e in projection.elements if e.key == "gospel")
        event = next(g for g in gospel.groups if g.relation == "narrated-event")
        self.assertEqual(len({c.subject for c in event.claims}), 1)
        for claim in event.claims:
            self.assertIn(claim.title, claim.display_label)
            self.assertIn(claim.title, chronology._group_display(event))

    def test_cana_healing_retains_derived_interval_and_exact_source_label(self) -> None:
        subject = "life-of-christ.healing-of-the-rulers-son-at-cana"
        for verse in (46, 53):
            answer = corpus.chronology(f"John.4.{verse}")
            claim = next(a.claim for a in answer.assertions if a.subject == subject)
            self.assertEqual(claim.basis_class, "derived")
            self.assertEqual(claim.date.precision, "interval")
            self.assertEqual(str(claim.date), "26 A.D. to 27 A.D.")
            self.assertEqual(claim.date.derivation["inputs"],
                             ["chronology.maas-auc-782-ad-29-calibration"])
        for verse in (45, 54):
            self.assertNotIn(subject, {a.subject for a in
                             corpus.chronology(f"John.4.{verse}").assertions})
        projected = chronology.annotations(legacy_dossier(TWENTIETH))
        gospel = next(e for e in projected.elements if e.key == "gospel")
        # John's final editing is a separate final-formation bound (shared
        # corpus since 2ba0a526bb, 2026-12-02); it follows, and never
        # displaces, the narrated event and the composition.
        self.assertEqual([g.relation for g in gospel.groups],
                         ["narrated-event", "composition", "final-formation"])
        claim = gospel.groups[0].claims[0]
        self.assertEqual(claim.label, "Passover, A.U.C. 779 - about Pentecost, 780")
        self.assertIn("The healing of the ruler's son at Cana", claim.display_label)
        self.assertIn("A.D. 26–27 (derived)", claim.display_label)
        self.assertNotIn("c. A.D.", claim.display_label)
        self.assertEqual(claim.profile, "catholic-traditional-v1")

    def test_old_testament_events_survive_and_precede_available_composition(self) -> None:
        dossier = legacy_dossier(FIFTEENTH)
        for locus in ("Gen.1.1", "Gen.12.4", "Ex.3.1", "Ex.16.1",
                      "Jos.6.20", "3Kings.6.1", "1Mach.4.52"):
            with self.subTest(locus=locus):
                status, reason, claims = chronology._claims_at(locus, None, None)
                self.assertTrue(any(c.relation == "narrated-event" for c in claims))
                element = dossier.element("epistle")._replace(
                    loci=(locus,), claims=tuple(claims),
                    publication_status=status, publication_reason=reason,
                    publication_claims=tuple(claims),
                )
                projection = chronology.annotations(dossier._replace(elements=(element,)))
                groups = projection.elements[0].groups
                self.assertEqual(groups[0].relation, "narrated-event")
                self.assertTrue(all(group.claims for group in groups))
                self.assertCountEqual(
                    [(c.relation, c.subject, c.label, c.disposition)
                     for group in groups for c in group.claims],
                    [(c.relation, c.subject, c.label, c.disposition) for c in claims],
                )
                for group in groups:
                    self.assertEqual(len({c.subject for c in group.claims}), 1)
                if locus.startswith(("Jos.", "3Kings.", "1Mach.")):
                    self.assertIn("composition", [g.relation for g in groups])
                if locus.startswith(("3Kings.", "1Mach.")):
                    events = [g for g in groups if g.relation == "narrated-event"]
                    self.assertGreater(len(events), 1)
                    for group in events:
                        self.assertIn(group.claims[0].title,
                                      chronology._group_display(group))

    def test_old_testament_book_genre_does_not_invent_an_event_gap(self) -> None:
        dossier = legacy_dossier(FIFTEENTH)
        status, reason, claims = chronology._claims_at("Job.1.1", None, None)
        element = dossier.element("epistle")._replace(
            loci=("Job.1.1",), publication_status=status,
            publication_reason=reason, publication_claims=tuple(claims),
        )
        projected = chronology.annotations(dossier._replace(elements=(element,)))
        self.assertTrue(all(group.claims for group in projected.elements[0].groups))
        self.assertNotIn("No narrated-event", chronology.render_annotations_text(projected))

    def test_century_notation_never_prints_its_unasserted_endpoints(self) -> None:
        cases = {
            "Job.1.1": (
                "Probably sometime between the seventh and fifth centuries B.C.",
                "B.C. 700–401",
            ),
            "2Esd.12.11": (
                "If the list is authorial, the author's work dates to the first "
                "decades of the fourth century B.C.",
                "B.C. 400–301",
            ),
        }
        for locus, (expected, forbidden) in cases.items():
            with self.subTest(locus=locus):
                _status, _reason, claims = chronology._claims_at(
                    locus, None, None
                )
                claim = next(
                    claim
                    for claim in claims
                    if claim.date in ("700 B.C. to 401 B.C.",
                                      "400 B.C. to 301 B.C.")
                )
                rendered = chronology.concise_display_label(claim)
                self.assertEqual(rendered, expected)
                self.assertNotEqual(rendered, forbidden)

        # Proper 55's actual year ranges remain concise because their source
        # labels state years; they are not whole-century notation envelopes.
        displays = {
            claim["display_label"]
            for element in self.payload()["elements"]
            for group in element["groups"]
            for claim in group["claims"]
        }
        self.assertIn("A.D. 49–50", displays)
        self.assertIn("c. A.D. 90–100", displays)

    def test_record_header_scopes_the_generated_display_exception(self) -> None:
        rendered = chronology.render(legacy_dossier(FIFTEENTH))
        header = rendered.partition("\nschema = ")[0]
        self.assertIn(
            "only value a manually authored\n# guide may display", header
        )
        self.assertIn("sole permitted display exception", header)
        self.assertIn("proper-chronology annotations", header)
        self.assertIn("retains the raw\n# `label` and claim `profile`", header)
        self.assertIn("No manual consumer may mint or edit one", header)
        self.assertIn("`claims` are the full audit union", header)
        self.assertIn("`publication_claims`", header)
        self.assertIn("exact across-all-loci intersection", header)

    def test_omitted_profile_records_the_effective_corpus_default(self) -> None:
        expected = corpus.load().default_profile
        dossier = legacy_dossier(FIFTEENTH)
        self.assertEqual(dossier.profile, expected)

        record = self.run_command("record", "--document", FIFTEENTH)
        self.assertEqual(record.returncode, 0, record.stderr)
        self.assertEqual(tomllib.loads(record.stdout)["profile"], expected)

        projection = self.payload()
        self.assertEqual(projection["profile"], expected)
        self.assertNotEqual(projection["profile"], "")

    def test_explicit_leaf_profile_is_preserved(self) -> None:
        selected = "catholic-traditional-v1"
        dossier = legacy_dossier(FIFTEENTH, profile=selected)
        self.assertEqual(dossier.profile, selected)
        self.assertEqual(
            {claim.profile for element in dossier.elements for claim in element.claims},
            {selected},
        )
        done = self.run_tool(
            "--document", FIFTEENTH, "--profile", selected, "--format", "json"
        )
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["profile"], selected)
        record = self.run_command(
            "record", "--document", FIFTEENTH, "--profile", selected
        )
        self.assertEqual(record.returncode, 0, record.stderr)
        self.assertEqual(tomllib.loads(record.stdout)["profile"], selected)

    def test_loci_reports_the_effective_profile_in_both_formats(self) -> None:
        default = corpus.load().default_profile
        omitted = self.run_command("loci", "--document", FIFTEENTH, "--json")
        self.assertEqual(omitted.returncode, 0, omitted.stderr)
        self.assertEqual(json.loads(omitted.stdout)["profile"], default)
        omitted_plain = self.run_command("loci", "--document", FIFTEENTH)
        self.assertEqual(omitted_plain.returncode, 0, omitted_plain.stderr)
        self.assertEqual(
            omitted_plain.stdout.splitlines()[0], f"profile: {default}"
        )

        selected = "catholic-traditional-v1"
        explicit = self.run_command(
            "loci", "--document", FIFTEENTH, "--profile", selected, "--json"
        )
        self.assertEqual(explicit.returncode, 0, explicit.stderr)
        self.assertEqual(json.loads(explicit.stdout)["profile"], selected)

        plain = self.run_command(
            "loci", "--document", FIFTEENTH, "--profile", selected
        )
        self.assertEqual(plain.returncode, 0, plain.stderr)
        self.assertEqual(plain.stdout.splitlines()[0], f"profile: {selected}")

    def test_nondefault_profiles_are_inspection_only_for_artifacts(self) -> None:
        selected = "catholic-traditional-v1"
        default = corpus.load().default_profile
        self.assertNotEqual(selected, default)
        for command in ("record", "annotations"):
            for action in ("--write", "--check"):
                with self.subTest(command=command, action=action):
                    # The deliberately nonexistent provider makes this safe
                    # even if the guard regresses: no live leaf can be written.
                    done = self.run_command(
                        command,
                        "--document", FIFTEENTH,
                        "--provider", "definitely-missing",
                        "--profile", selected,
                        action,
                    )
                    self.assertNotEqual(done.returncode, 0)
                    self.assertIn(f"profile '{selected}' is inspection-only",
                                  done.stderr)
                    self.assertIn(f"default profile '{default}'", done.stderr)

    def test_help_states_the_fixed_publication_profile_policy(self) -> None:
        for command in ("record", "annotations"):
            with self.subTest(command=command):
                done = self.run_command(command, "--help")
                self.assertEqual(done.returncode, 0, done.stderr)
                help_text = " ".join(done.stdout.split())
                self.assertIn("non-default profiles are inspection-only",
                              help_text)
                self.assertIn("default-profile", help_text)

    def test_audit_claims_and_element_wide_publication_intersection_are_distinct(self) -> None:
        trinity = chronology.dossier(TRINITY).element("introit")
        self.assertIsNotNone(trinity)
        self.assertEqual(len(trinity.claims), 3)
        david, = (claim for claim in trinity.claims if claim.relation == "traditional-attribution")
        self.assertEqual(david.subject, "israel.monarchy.david-traditional-era")
        self.assertEqual([reach.locus for reach in david.reaches], ["Ps.8.2"])
        self.assertEqual(trinity.publication_claims, ())
        self.assertEqual(trinity.status, "composition-only")
        self.assertEqual(trinity.publication_status, chronology.NONUNIFORM)
        self.assertIn("element-wide Date cell", trinity.publication_reason)

        gradual = chronology.dossier(EIGHTH).element("gradual")
        self.assertIsNotNone(gradual)
        subjects = {claim.subject for claim in gradual.claims}
        self.assertIn("israel.monarchy.david-flight-from-absalom", subjects)
        self.assertIn("israel.monarchy.david-in-the-desert-of-maon", subjects)
        self.assertIn("israel.exile.first-captivity", subjects)
        publication_subjects = {
            claim.subject for claim in gradual.publication_claims
        }
        self.assertIn(
            "israel.monarchy.david-flight-from-absalom", publication_subjects
        )
        self.assertNotIn(
            "israel.monarchy.david-in-the-desert-of-maon", publication_subjects
        )
        self.assertNotIn("israel.exile.first-captivity", publication_subjects)
        self.assertEqual(gradual.status, "dated")
        absalom = next(
            claim
            for claim in gradual.publication_claims
            if claim.subject == "israel.monarchy.david-flight-from-absalom"
        )
        self.assertEqual(
            {(reach.locus, reach.scope) for reach in absalom.reaches},
            {("Ps.30.3", "Ps.30"), ("Ps.70.1", "Ps.62 Ps.70")},
        )

        gospel = chronology.dossier(NINTH).element("gospel")
        self.assertIsNotNone(gospel)
        self.assertEqual(
            {claim.relation for claim in gospel.claims},
            {"composition", "prophetic-referent"},
        )
        self.assertEqual(
            {claim.relation for claim in gospel.publication_claims},
            {"composition"},
        )
        self.assertEqual(gospel.status, "dated")
        self.assertEqual(gospel.publication_status, "composition-only")

    def test_attestation_only_status_survives_publication_projection(self) -> None:
        dossier = legacy_dossier(FIFTEENTH)
        introit = dossier.element("introit")
        self.assertIsNotNone(introit)
        attestation = introit.claims[0]._replace(
            relation="textual-attestation"
        )
        held, status, reason = chronology._common_claims(
            [(attestation.reaches[0].locus, "attestation-only", "", [attestation])]
        )
        self.assertEqual(status, "attestation-only")
        element = introit._replace(
            status="attestation-only",
            reason=reason,
            claims=held,
            publication_status=status,
            publication_reason=reason,
            publication_claims=held,
        )
        projection = chronology.annotations(
            dossier._replace(elements=(element,))
        ).elements[0]
        self.assertEqual(projection.status, "attestation-only")
        self.assertEqual([g.relation for g in projection.groups],
                         ["historical-setting", "textual-attestation"])
        self.assertEqual(projection.groups[0].claims, ())

    def test_record_preserves_full_audit_and_reach_provenance(self) -> None:
        parsed = tomllib.loads(chronology.render(chronology.dossier(EIGHTH)))
        self.assertEqual(parsed["schema"], 2)
        gradual = next(
            element for element in parsed["elements"]
            if element["key"] == "gradual"
        )
        self.assertEqual(gradual["status"], "dated")
        self.assertEqual(gradual["publication_status"], "dated")
        self.assertIn(
            "israel.monarchy.david-in-the-desert-of-maon",
            {claim["subject"] for claim in gradual["claims"]},
        )
        absalom = next(
            claim for claim in gradual["publication_claims"]
            if claim["subject"]
            == "israel.monarchy.david-flight-from-absalom"
        )
        self.assertEqual(
            {
                (reach["locus"], reach["scope"], reach["inherited"])
                for reach in absalom["reaches"]
            },
            {
                ("Ps.30.3", "Ps.30", True),
                ("Ps.70.1", "Ps.62 Ps.70", True),
            },
        )

        ninth = tomllib.loads(chronology.render(chronology.dossier(NINTH)))
        gospel = next(
            element for element in ninth["elements"]
            if element["key"] == "gospel"
        )
        self.assertIn(
            "prophetic-referent",
            {claim["relation"] for claim in gospel["claims"]},
        )
        self.assertNotIn(
            "prophetic-referent",
            {claim["relation"] for claim in gospel["publication_claims"]},
        )

    def test_annotation_json_carries_every_publication_reach(self) -> None:
        payload = self.payload(EIGHTH)
        gradual = next(
            element for element in payload["elements"]
            if element["key"] == "gradual"
        )
        absalom = next(
            claim
            for group in gradual["groups"]
            for claim in group["claims"]
            if claim["subject"]
            == "israel.monarchy.david-flight-from-absalom"
        )
        self.assertEqual(
            {
                (reach["locus"], reach["scope"], reach["inherited"])
                for reach in absalom["reaches"]
            },
            {
                ("Ps.30.3", "Ps.30", True),
                ("Ps.70.1", "Ps.62 Ps.70", True),
            },
        )

    def test_all_formats_are_byte_stable(self) -> None:
        for output_format in ("text", "json", "tex"):
            with self.subTest(format=output_format):
                first = self.run_tool(
                    "--document", FIFTEENTH, "--format", output_format
                )
                second = self.run_tool(
                    "--document", FIFTEENTH, "--format", output_format
                )
                self.assertEqual(first.returncode, 0, first.stderr)
                self.assertEqual(second.returncode, 0, second.stderr)
                self.assertEqual(first.stdout.encode(), second.stdout.encode())

    def test_tex_keeps_every_raw_claim_but_renders_the_display_label(self) -> None:
        payload = self.payload()
        done = self.run_tool("--document", FIFTEENTH, "--format", "tex")
        self.assertEqual(done.returncode, 0, done.stderr)
        rendered = done.stdout
        self.assertIn(
            r"\newcommand{\chronologyannotationclaim}[6]{#6}", rendered
        )
        self.assertIn(
            r"\newcommand{\chronologyannotationreach}[3]{}", rendered
        )
        self.assertIn(
            r"\newcommand{\chronologyannotationgroup}[3]{#3}", rendered
        )
        self.assertIn(
            r"\newcommand{\chronologyannotation}[1]{%", rendered
        )
        self.assertNotIn(r"\providecommand{\chronologyannotation", rendered)
        self.assertIn(r"\textbf{Traditional attribution} -- disputed:", rendered)
        self.assertIn(r"\textbf{Composition} -- disputed:", rendered)
        self.assertIn(r"\textbf{Event}:", rendered)
        for element in payload["elements"]:
            self.assertEqual(
                rendered.count(
                    f"triptychchronologyannotation@{element['key']}\\endcsname"
                ),
                1,
            )
            key = f"triptychchronologyannotation@{element['key']}\\endcsname"
            cell = rendered.split(key, 1)[1].split("\n}", 1)[0]
            for group in element["groups"]:
                # Equal dates can have different sources. Each raw reading
                # stays in this cell, while the visible date appears once.
                shown = set()
                for claim in group["claims"]:
                    raw = chronology.tex_escape(claim["label"])
                    value = claim["display_label"]
                    display = "" if value.casefold() in shown else chronology.tex_escape(value)
                    self.assertIn(f"{{{raw}}}{{{display}}}", cell)
                    shown.add(value.casefold())

        # These are the exact compact forms that replace Proper 55's widest
        # copied source labels; all alternatives remain present above.
        self.assertIn("{A.D. 56}", rendered)
        self.assertIn(
            "{Evangelium Lucae praecessisse librum Actuum Apostolorum}",
            rendered,
        )
        self.assertIn(
            "{composition}{catholic-traditional-v1}{disputed}", rendered
        )
        self.assertNotIn("B.C..", rendered)
        self.assertNotIn("imprisonment....", rendered)
        self.assertIn(
            "\\chronologyannotationgroup{narrated-event}{",
            rendered,
        )

        eighth = self.run_tool("--document", EIGHTH, "--format", "tex")
        self.assertEqual(eighth.returncode, 0, eighth.stderr)
        self.assertIn(
            r"\chronologyannotationreach{Ps.30.3}{Ps.30}{true}",
            eighth.stdout,
        )
        self.assertIn(
            r"\chronologyannotationreach{Ps.70.1}{Ps.62 Ps.70}{true}",
            eighth.stdout,
        )

    def test_textual_attestation_has_a_publication_label(self) -> None:
        self.assertEqual(
            chronology._relation_label("textual-attestation"),
            "Textual attestation",
        )

    def test_tex_escapes_every_argument_metacharacter(self) -> None:
        self.assertEqual(
            chronology.tex_escape(r"\{}#$%&_^~–—…"),
            (r"\textbackslash{}\{\}\#\$\%\&\_\textasciicircum{}"
             r"\textasciitilde{}-----..."),
        )

    def test_preferred_status_is_not_relabelled_disputed(self) -> None:
        payload = self.payload(FOURTEENTH)
        offertory = next(
            element for element in payload["elements"]
            if element["key"] == "offertory"
        )
        setting = next(
            group for group in offertory["groups"]
            if group["relation"] == "superscription-setting"
        )
        self.assertEqual(setting["relation"], "superscription-setting")
        self.assertEqual(setting["status"], "preferred")
        self.assertEqual(len(setting["claims"]), 1)

    def test_every_disposition_mix_reads_as_labelled_english(self) -> None:
        """A disposition word never runs into the source label after it.

        The old projection printed "Preferred In the eighth year of his
        reign; alternatives A.M. 3405" -- a capital mid-phrase with no
        punctuation. Each mix of dispositions is rendered here in both the
        text view and the visible TeX a Date cell (and the web edition made
        from it) displays; one-disposition groups keep their bare form.
        """
        def claim(disposition: str, display: str, label: str) -> chronology.AnnotationClaim:
            return chronology.AnnotationClaim(
                subject="fixture.subject", title="Fixture", relation="composition",
                label=label, display_label=display, date=label, precision="relative",
                disposition=disposition, profile="catholic-traditional-v1",
                sources=("fixture",), reaches=(),
            )

        eighth = claim("preferred", "In the eighth year of his reign",
                       "in the eighth year of his reign")
        am = claim("alternate", "A.M. 3405", "A.M. 3405")
        bc = claim("alternate", "B.C. 597", "597 B.C.")
        first = claim("disputed", "A.D. 61", "61")
        second = claim("disputed", "A.D. 62–64", "at Rome (A.D. 62-64)")
        cases = {
            (eighth, am, bc):
                "Composition: Preferred: In the eighth year of his reign; "
                "alternatives: A.M. 3405, B.C. 597.",
            (eighth, am):
                "Composition: Preferred: In the eighth year of his reign; "
                "alternative: A.M. 3405.",
            (am, first, second):
                "Composition -- disputed: Alternative: A.M. 3405; "
                "disputed: A.D. 61, A.D. 62–64.",
            (eighth, first):
                "Composition -- disputed: Preferred: In the eighth year of "
                "his reign; disputed: A.D. 61.",
            (eighth, am, first):
                "Composition -- disputed: Preferred: In the eighth year of "
                "his reign; alternative: A.M. 3405; disputed: A.D. 61.",
            # One disposition: unlabelled, exactly as before.
            (eighth,): "Composition: In the eighth year of his reign.",
            (first, second): "Composition -- disputed: A.D. 61; A.D. 62–64.",
        }
        run_on = re.compile(r"\b(?:preferred|alternatives?|disputed)\b(?!:)", re.I)
        for claims, expected in cases.items():
            with self.subTest(dispositions=[c.disposition for c in claims]):
                group = chronology.AnnotationGroup(
                    relation="composition",
                    status=chronology._group_status(claims),
                    reason="", claims=claims,
                )
                self.assertEqual(chronology._group_display(group), expected)
                self.assertIsNone(run_on.search(expected))

                tex = chronology._tex_group(group)
                for one in claims:  # the raw source label stays verbatim
                    self.assertIn(
                        f"{{{chronology.tex_escape(one.label)}}}"
                        f"{{{chronology.tex_escape(one.display_label)}}}", tex
                    )
                visible = re.sub(r"\\chronologyannotationclaim(?:\{[^{}]*\}){5}"
                                 r"\{([^{}]*)\}", r"\1", tex)
                self.assertEqual(
                    visible,
                    rf"\chronologyannotationgroup{{composition}}{{{group.status}}}"
                    "{" + chronology.tex_escape(expected).replace(
                        "Composition", r"\textbf{Composition}", 1) + "}",
                )

        # The disputed Epistle and the preferred setting retain different headings.
        fifteenth = chronology.annotations(legacy_dossier(FIFTEENTH))
        sixteenth = chronology.annotations(chronology.dossier(SIXTEENTH))
        epistle = next(e for e in fifteenth.elements if e.key == "epistle")
        communion = next(e for e in sixteenth.elements if e.key == "communion")
        setting = next(g for g in communion.groups
                       if g.relation == "superscription-setting")
        self.assertEqual(
            chronology._group_display(epistle.groups[0]),
            "Composition -- disputed: A.D. 49–50; c. A.D. 53–54; A.D. 55; A.D. 56; "
            "A.D. 57; A.D. 58; c. A.D. 56; About twenty-three years after our "
            "Lord’s ascension; The council of Jerusalem, four years before.",
        )
        self.assertEqual(
            chronology._group_display(setting),
            "Superscription setting: Preferred: The first captivity of Juda, "
            "under Joakim, In the third year of the reign of Joakim, king of "
            "Juda; alternative: The first captivity of Juda, under Joakim, "
            "A.M. 3398.",
        )

    def test_write_and_check_hold_the_generated_tex_exactly(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "src" / "gpt" / FIFTEENTH
            target.parent.mkdir(parents=True)
            shutil.copytree(ROOT / "src" / "gpt" / FIFTEENTH, target)
            (root / "src" / "sources").symlink_to(ROOT / "src" / "sources")
            annotation_file = target / chronology.ANNOTATIONS_RECORD
            annotation_file.unlink(missing_ok=True)

            default = corpus.load().default_profile
            common = (
                "--root", str(root), "--provider", "gpt",
                "--document", FIFTEENTH, "--profile", default,
            )
            missing = self.run_tool(*common, "--check")
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("does not exist", missing.stderr)

            written = self.run_tool(*common, "--write")
            self.assertEqual(written.returncode, 0, written.stderr)
            self.assertTrue(annotation_file.is_file())
            expected = self.run_tool(*common, "--format", "tex")
            self.assertEqual(annotation_file.read_bytes(),
                             expected.stdout.encode())

            current = self.run_tool(*common, "--check")
            self.assertEqual(current.returncode, 0, current.stderr)

            # The sibling audit record has the same fixed publication-profile
            # contract, including when the default is stated explicitly.
            record_file = target / chronology.RECORD
            record_file.unlink(missing_ok=True)
            record_write = self.run_command("record", *common, "--write")
            self.assertEqual(record_write.returncode, 0, record_write.stderr)
            self.assertEqual(
                tomllib.loads(record_file.read_text(encoding="utf-8"))["profile"],
                default,
            )
            record_check = self.run_command("record", *common, "--check")
            self.assertEqual(record_check.returncode, 0, record_check.stderr)

            annotation_file.write_text(
                annotation_file.read_text(encoding="utf-8") + "% edited\n",
                encoding="utf-8",
            )
            drifted = self.run_tool(*common, "--check")
            self.assertNotEqual(drifted.returncode, 0)
            self.assertIn("not the current chronology annotation projection",
                          drifted.stderr)

    def test_non_tex_write_or_check_is_refused(self) -> None:
        for action in ("--write", "--check"):
            with self.subTest(action=action):
                done = self.run_tool(
                    "--document", FIFTEENTH, "--format", "json", action
                )
                self.assertNotEqual(done.returncode, 0)
                # --format json makes errors machine-readable.
                self.assertEqual(json.loads(done.stderr)["code"], "refused")


NINETEENTH = f"{COLLECTION}/temporal/59-nineteenth-after-pentecost"
SEVENTEENTH = f"{COLLECTION}/temporal/57-seventeenth-after-pentecost"


def _claim(precision: str, date: str, label: str, **fields) -> chronology.Claim:
    values = dict(
        relation="composition", subject="fixture.subject", title="Fixture",
        label=label, date=date, precision=precision, disposition="preferred",
        answerability="answerable", basis_class="traditional-catholic",
        profile="catholic-traditional-v1", sources=("fixture",), reaches=(),
    )
    values.update(fields)
    return chronology.Claim(**values)


class ReaderFacingDisplayTests(unittest.TestCase):
    """The three display defects published Date cells carried until 2026-10-01.

    Each printed what the corpus holds in a form a reader could not use: a
    duration labelled twice and its source sentence printed as the page's own
    words ("Prophecy given: Duration: From Ezek. xxix, 17 it appears ..."); a
    comparison headed by an internal profile id and a chronology status
    ("Comparison (catholic-critical-v1) -- Composition -- composition-only");
    and a span whose source said "around" printed as an exact span.
    """

    def test_a_duration_is_quoted_once_and_never_labelled_twice(self) -> None:
        claim = _claim(
            "duration",
            "From Ezek. xxix, 17 it appears that he prophesied during at "
            "least twenty-two years",
            "he prophesied during at least twenty-two years",
            relation="prophecy-given",
        )
        self.assertEqual(
            chronology.concise_display_label(claim),
            "\N{LEFT DOUBLE QUOTATION MARK}he prophesied during at least "
            "twenty-two years\N{RIGHT DOUBLE QUOTATION MARK} (duration)",
        )
        # The corpus's own duration, as the Seventeenth Sunday's Offertory
        # (Dan 9) prints it, in the text view and in the visible TeX.
        found = chronology.annotations(chronology.dossier(SEVENTEENTH))
        offertory = next(e for e in found.elements if e.key == "offertory")
        setting = next(g for g in offertory.groups
                       if g.relation == "historical-setting")
        self.assertEqual(
            chronology._group_display(setting),
            "Historical setting: The seventy years of servitude to Babylon, "
            "\N{LEFT DOUBLE QUOTATION MARK}seventy years"
            "\N{RIGHT DOUBLE QUOTATION MARK} (duration).",
        )
        tex = chronology._tex_group(setting)
        self.assertIn("{seventy years}{The seventy years of servitude to Babylon, "
                      "``seventy years'' (duration)}", tex)
        for rendered in (chronology._group_display(setting), tex,
                         chronology.render_annotations_text(found)):
            self.assertNotIn("Duration:", rendered)
            self.assertNotIn("serve the king of Babylon", rendered.split(
                "\\chronologyannotationclaim")[0])

    def test_a_label_saying_around_keeps_its_hedge(self) -> None:
        span = "80 A.D. to 100 A.D."
        for label in ("around A.D. 80–100", "circa A.D. 80-100",
                      "c. A.D. 80–100", "ca. 80-100 A.D.",
                      "from the year 80 to 100 (approximately)"):
            with self.subTest(label=label):
                self.assertEqual(
                    chronology.concise_display_label(
                        _claim("interval", span, label)),
                    "c. A.D. 80–100")
        # Not hedges: an exact span, and the "C." of ante Christum.
        self.assertEqual(chronology.concise_display_label(
            _claim("interval", span, "A.D. 80–100")), "A.D. 80–100")
        self.assertEqual(chronology.concise_display_label(
            _claim("interval", "485 B.C. to 424 B.C.",
                   "A. M. 3519, A. C. 485-424")), "B.C. 485–424")
        # The corpus's own "around A.D. 80–100", in the Nineteenth Sunday's
        # Epistle comparison, which printed "A.D. 80-100" until 2026-10-01.
        found = chronology.annotations(chronology.dossier(NINETEENTH))
        epistle = next(e for e in found.elements if e.key == "epistle")
        compared = next(g for g in epistle.groups if g.requested_profile)
        self.assertEqual([c.label for c in compared.claims],
                         ["around A.D. 80–100"])
        self.assertTrue(compared.claims[0].display_label.endswith(
            ", c. A.D. 80–100"))

    def test_a_hedge_on_a_season_is_not_a_hedge_on_the_year(self) -> None:
        """"about Easter A.D. 57" states the year and hedges the season; the
        year is stored exact, and the display does not make it approximate.
        The same holds for a span: a hedge counts only where it governs a
        year (`hedges_the_year`, shared with the content preflight)."""
        self.assertEqual(chronology.concise_display_label(
            _claim("year", "57 A.D.", "about Easter A.D. 57")), "A.D. 57")
        for label, date, expected in (
            # "about" hedges the point in the year, not the year.
            ("about the end of the year 63 or the beginning of 64",
             "63 A.D. to 64 A.D.", "A.D. 63–64"),
            # "about" hedges an interval of years; 51 and 54 are stated.
            ("began about three years previously, in 51 ... probably in 54",
             "51 A.D. to 54 A.D.", "A.D. 51–54"),
            # and a hedge that does govern the year still prints "c.".
            ("about the years 64-67", "64 A.D. to 67 A.D.", "c. A.D. 64–67"),
        ):
            with self.subTest(label=label):
                self.assertEqual(chronology.concise_display_label(
                    _claim("interval", date, label)), expected)
        self.assertFalse(chronology.hedges_the_year("about Easter A.D. 57"))
        self.assertTrue(chronology.hedges_the_year("about the year 70"))

    def test_source_wording_after_a_subject_title_continues_the_sentence(self) -> None:
        boundary = _claim("boundary", "post-A.D. 70 date", "post-A.D. 70 date",
                          title="The Greek Gospel of Matthew in the NABRE introduction")
        self.assertEqual(chronology.concise_display_label(boundary),
                         "Post-A.D. 70 date")
        self.assertEqual(
            chronology._annotation_claim(boundary, name_subject=True).display_label,
            "The Greek Gospel of Matthew in the NABRE introduction, "
            "post-A.D. 70 date")

    def test_a_comparison_is_named_for_a_reader_and_not_by_its_id(self) -> None:
        found = chronology.annotations(chronology.dossier(NINETEENTH))
        by_key = {e.key: e for e in found.elements}
        gospel = next(g for g in by_key["gospel"].groups if g.requested_profile)
        epistle = next(g for g in by_key["epistle"].groups if g.requested_profile)
        self.assertEqual(
            chronology._group_display(gospel),
            "Composition (Catholic critical chronology, for comparison): The "
            "Greek Gospel of Matthew in the NABRE introduction, post-A.D. 70 "
            "date.")
        self.assertEqual(
            chronology._group_display(epistle),
            "Composition (Catholic critical chronology, for comparison) -- "
            "disputed: Ephesians under the later-disciple hypothesis "
            "(approximate), c. A.D. 80–100.")
        for group in (gospel, epistle):
            tex = chronology._tex_group(group, comparison_enabled=True)
            # The id and the chronology status stay sealed for audit ...
            self.assertTrue(tex.startswith(
                r"\chronologyannotationcomparisongroup{catholic-critical-v1}"
                r"{composition}{composition-only}{"))
            # ... and what a reader sees carries neither.
            visible = re.sub(
                r"\\chronologyannotationreach(?:\{[^{}]*\}){3}", "", tex)
            visible = re.sub(
                r"\\chronologyannotationcomparisonclaim(?:\{[^{}]*\}){7}"
                r"\{([^{}]*)\}", r"\1", visible)
            visible = visible.partition("{composition-only}")[2]
            self.assertNotIn("catholic-critical-v1", visible)
            self.assertNotIn("composition-only", visible)
            self.assertNotIn("Comparison (", visible)

    def test_one_value_two_sources_is_shown_once_and_sealed_twice(self) -> None:
        """KI-012, reproduced 2026-10-01 at 1962 identity 11 (Holy Family):
        Luke 2:42 (preferred) and the Catholic Encyclopedia repeating it
        (alternate) printed as a disagreement with itself."""
        holy_family = f"{COLLECTION}/temporal/11-holy-family"
        found = chronology.annotations(chronology.dossier(holy_family))
        communion = next(e for e in found.elements if e.key == "communion")
        event = next(g for g in communion.groups
                     if g.relation == "narrated-event")
        self.assertEqual(
            sorted((c.disposition, c.label) for c in event.claims),
            [("alternate", "When he was twelve years old"),
             ("preferred", "when he was twelve years old")])
        self.assertEqual(chronology._group_display(event),
                         "Event: The Finding of Our Lord in the Temple, "
                         "when he was twelve years old.")
        tex = chronology._tex_group(event)
        self.assertEqual(tex.count(r"\chronologyannotationclaim"), 2)
        self.assertIn("{preferred}{when he was twelve years old}"
                      "{The Finding of Our Lord in the Temple, "
                      "when he was twelve years old}", tex)
        self.assertIn("{alternate}{When he was twelve years old}{}.", tex)
        self.assertNotIn("alternative", tex)

    def test_a_derived_claim_is_marked_wherever_it_is_displayed(self) -> None:
        """Guidance §10: a derived claim "is visibly derived wherever it is
        displayed". Until 2026-10-01 the Fifteenth Sunday printed Maas-derived
        years as "Event: A.D. 27." and "Event: A.D. 28.", the same words a
        source-stated year would print."""
        found = chronology.annotations(legacy_dossier(FIFTEENTH))
        by_key = {e.key: e for e in found.elements}
        for key, expected in (
            ("gospel", "Event: The raising of the widow's son at Naim, "
             "A.D. 27 (derived)."),
            ("communion", "Event: The Bread of Life discourse at Capharnaum, "
             "A.D. 28 (derived)."),
        ):
            with self.subTest(element=key):
                event = next(g for g in by_key[key].groups
                             if g.relation == "narrated-event")
                self.assertEqual(chronology._group_display(event), expected)
                self.assertIn(expected.split(": ", 1)[1].rstrip(".") + "}",
                              chronology._tex_group(event))
        # Every displayed claim, both ways round: marked if and only if its
        # corpus date carries a derivation.
        for element in found.elements:
            for group in element.groups:
                for claim in group.claims:
                    with self.subTest(subject=claim.subject, label=claim.label):
                        self.assertEqual(
                            claim.display_label.endswith("(derived)"),
                            claim.label.startswith("derived "))
        rendered = subprocess.run(
            [str(TOOL), "annotations", "--document", FIFTEENTH, "--format",
             "text"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(rendered.returncode, 0, rendered.stderr)
        # The leaf prints orientation-v3 rows: the event row's Date cell.
        self.assertIn("  Narrated event: The raising of the widow's son at Naim\n"
                      "  A.D. 27 (derived)\n", rendered.stdout)
        self.assertNotIn("  A.D. 27\n", rendered.stdout)

    def test_every_derivation_in_the_corpus_is_marked_and_nothing_else(self) -> None:
        """Over the whole corpus, not only the leaves that print one today."""
        held = corpus.load()
        marked = 0
        for holder in (held.events, held.units):
            for subject in holder.values():
                for claim in subject.claims:
                    projected = _claim(
                        claim.date.precision, str(claim.date), claim.date.label,
                        derived=claim.date.derived)
                    display = chronology.concise_display_label(projected)
                    with self.subTest(subject=subject.id, label=claim.date.label):
                        if claim.date.derived:
                            marked += 1
                            self.assertRegex(display, r"(?i)^derived\b|\(derived\)$")
                        else:
                            self.assertNotIn("(derived)", display)
        self.assertGreaterEqual(marked, 5)

    def test_the_record_witnesses_what_the_display_marks(self) -> None:
        """The record does not carry `derived`; it carries `basis_class`, and
        across the corpus a claim is `derived` in that class exactly when its
        date carries a derivation. If the two words ever disagree, the
        projection would no longer be a function of the record."""
        held = corpus.load()
        for holder in (held.events, held.units):
            for subject in holder.values():
                for index, claim in enumerate(subject.claims):
                    with self.subTest(claim=f"{subject.id}#{index}"):
                        self.assertEqual(claim.date.derived,
                                         claim.basis_class == "derived")
        record = tomllib.loads(chronology.render(legacy_dossier(FIFTEENTH)))
        claims = [claim for element in record["elements"]
                  for claim in element.get("claims", [])]
        self.assertTrue(claims)
        self.assertTrue(all("derived" not in claim for claim in claims),
                        "the record's bytes do not change to carry the mark")
        self.assertIn("derived", {claim["basis_class"] for claim in claims})

    def test_every_evidence_profile_has_a_reader_name(self) -> None:
        profiles = corpus.load().profiles
        for identifier, entry in profiles.items():
            if entry.get("kind", "evidence") != "evidence":
                continue
            with self.subTest(profile=identifier):
                name = (entry.get("display") or {}).get("reader_name", "")
                self.assertTrue(name.strip())
                self.assertNotIn(identifier, name)
                self.assertNotRegex(name, r"-v[0-9]+\b")

    def test_a_comparison_profile_without_a_reader_name_is_refused(self) -> None:
        from unittest import mock

        real = corpus.load()
        profiles = {key: dict(value) for key, value in real.profiles.items()}
        profiles["catholic-critical-v1"]["display"] = {
            key: value
            for key, value in profiles["catholic-critical-v1"]["display"].items()
            if key != "reader_name"
        }
        anonymous = real._replace(profiles=profiles)
        with mock.patch.object(chronology._chronology, "load",
                               return_value=anonymous):
            with self.assertRaisesRegex(chronology.ChronologyWiringError,
                                        "display.reader_name"):
                chronology.dossier(NINETEENTH)

    def test_multi_form_1962_nativity_produces_distinct_keys_and_three_gospel_rows(self) -> None:
        nativity = "liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord"
        dossier = chronology.dossier(nativity, provider="gemini")
        keys = [element.key for element in dossier.elements]
        self.assertEqual(len(keys), 33)
        self.assertEqual(len(keys), len(set(keys)))
        for prefix in ("night-", "dawn-", "day-"):
            self.assertIn(prefix + "introit", keys)
            self.assertIn(prefix + "gospel", keys)
        self.assertIn("dawn-collect-st-anastasia", keys)
        self.assertEqual(dossier.element("night-gospel").name, "Night Gospel")
        self.assertEqual(dossier.element("dawn-gospel").name, "Dawn Gospel")
        self.assertEqual(dossier.element("day-gospel").name, "Day Gospel")
        rows = chronology.orientation_rows(dossier, presentation="orientation-v4")
        gospel_keys = {
            passage.element_key
            for row in rows
            for passage in row.passages
            if passage.element_key in {"night-gospel", "dawn-gospel", "day-gospel"}
        }
        self.assertEqual(gospel_keys, {"night-gospel", "dawn-gospel", "day-gospel"})


if __name__ == "__main__":
    unittest.main()
