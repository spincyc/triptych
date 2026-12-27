"""The provider-neutral table owns its complete wording, order and evidence."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _chronology as corpus
import _proper_chronology as chronology
import chronology_review_diff as review
from tools.tests.test_chronology import load_tool

BASE = "liturgy/roman-rite/1962/propers/temporal/"


class SharedTableTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.found = chronology.dossier(BASE + "f02-all-saints", provider="gpt")
        cls.projection = chronology.annotations(cls.found)

    def test_palm_sunday_procession_and_conditional_gospel(self):
        found = chronology.dossier(BASE + "26-second-sunday-of-the-passion", provider="gpt")
        keys = [element.key for element in found.elements]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual([key for key in keys if key.startswith("procession-antiphon")],
                         [f"procession-antiphon-{i}" for i in range(1, 8)])
        psalm = found.element("second-antiphon-at-the-distribution-of-palms")
        self.assertEqual([v for v in psalm.loci if v.startswith("Ps.")],
                         [f"Ps.46.{i}" for i in range(2, 11)])
        self.assertIn("Ps.147.9", found.element("procession-antiphon-5").loci)
        rows = chronology.orientation_rows(found, chronology.ORIENTATION_V4)
        for key in ("gospel-of-the-blessing-of-palms", "passion-according-to-matthew", "gospel-vel"):
            loci = [v for row in rows if row.group.relation == "narrated-event"
                    for p in row.passages if p.element_key == key for v in p.loci]
            self.assertEqual(set(loci), set(found.element(key).loci))
        captions = {p.loci: row.context_label for row in rows if row.context_label for p in row.passages}
        self.assertIn("hears", captions["John.12.12",])
        self.assertIn("lion", captions["Ps.21.20", "Ps.21.22"])
        after = [row.context_label for row in rows if row.group.relation == "narrated-event"
                 and any(p.loci == ("Matt.27.53",) for p in row.passages)]
        self.assertEqual(len(after), 1)
        self.assertIn("After Jesus rises", after[0])
        self.assertEqual(found.element("gospel-vel").loci, tuple(f"Matt.27.{i}" for i in range(45, 53)))

    def test_separate_settings_for_the_verses_of_the_lent_iii_gradual(self):
        found = chronology.dossier(BASE + "23-third-sunday-of-lent", provider="gpt")
        rows = chronology.orientation_rows(found, chronology.ORIENTATION_V4)
        settings = {p.loci: row.context_label for row in rows if row.group.relation == "historical-setting"
                    for p in row.passages if p.element_key == "gradual"}
        self.assertIn("retreat", settings["Ps.9.4",])
        self.assertIn("rise", settings["Ps.9.20",])

    def test_same_appointments_and_evidence_have_identical_provider_tables(self):
        for name in ("f01-christ-the-king", "f02-all-saints"):
            projections = [chronology.annotations(chronology.dossier(BASE + name, provider=provider))
                           for provider in ("gpt", "claude")]
            self.assertEqual(chronology.render_orientation_table(projections[0]),
                             chronology.render_orientation_table(projections[1]))
            self.assertEqual(projections[0].orientation_rows, projections[1].orientation_rows)

    def test_shorter_display_preserves_every_candidate_and_exact_locus(self):
        expected = {(e.key, r.locus, c.subject, c.relation, c.profile, c.label)
                    for e in self.found.elements for c in e.claims for r in c.reaches}
        actual = {(p.element_key, locus, c.subject, c.relation, c.profile, c.label)
                  for row in self.projection.orientation_rows for p in row.passages
                  for locus in p.loci for c in row.group.claims}
        self.assertEqual(actual, expected)
        matthew = "composition.gospel-of-matthew"
        evidence = corpus.chronology("Matt.5.1", evidence=True)
        preserved = {a.claim.date.label for a in evidence.assertions
                     if a.subject == matthew and a.claim.answerability == "preserved"}
        self.assertEqual(preserved, {"about A.D. 38-45", "the years 40-45"})
        answerable = {a.claim.date.label for a in evidence.assertions
                      if a.subject == matthew and a.claim.answerability == "answerable"}
        for key in ("gospel", "alleluia", "communion"):
            visible = [c.label for row in self.projection.orientation_rows
                       if row.passages[0].element_key == key for c in row.group.claims
                       if c.subject == matthew]
            self.assertCountEqual(visible, answerable)

    def test_context_introduced_in_v4_preserves_the_v3_appointment(self):
        found = chronology.dossier(BASE + "46-sixth-after-pentecost", provider="gpt")
        caption = corpus.OrientationContext(
            (corpus.Span("vulgate", "Ps", 16, 5, 7),),
            "The psalmist prays for steady steps", ("bible:douay-rheims:Ps.16.5",),
            "The petitioner asks for guidance.", since_presentation=chronology.ORIENTATION_V4)
        earlier = found._replace(orientation_contexts=())
        current = found._replace(orientation_contexts=(caption,))
        self.assertEqual(chronology.orientation_rows(current, chronology.ORIENTATION_V3),
                         chronology.orientation_rows(earlier, chronology.ORIENTATION_V3))
        rows = chronology.orientation_rows(current, chronology.ORIENTATION_V4)
        self.assertIn(caption.label, [row.context_label for row in rows])

    def test_superscription_context_keeps_the_date_and_requires_an_explicit_occasion(self):
        found = chronology.dossier(BASE + "48-eighth-after-pentecost", provider="gpt")
        caption = corpus.OrientationContext(
            (corpus.Span("vulgate", "Ps", 17, 28, 32),),
            "David sings of deliverance from Saul", ("bible:douay-rheims:Ps.17.1",),
            "The title names Saul among David’s enemies.")

        def setting(dossier):
            rows = chronology.orientation_rows(dossier, chronology.ORIENTATION_V4)
            return next(row for row in rows if row.group.relation == "superscription-setting"
                        and row.passages[0].loci[0] == "Ps.17.28")

        original = setting(found._replace(orientation_contexts=(caption,)))
        self.assertFalse(original.context_label)
        dated = setting(found._replace(orientation_contexts=(caption._replace(dated_occasion=True),)))
        self.assertEqual(dated.context_label, caption.label)
        self.assertIn(caption.sources[0], dated.context_sources)
        self.assertEqual(chronology.orientation_date(original), chronology.orientation_date(dated))

    def test_opening_utterance_requires_opt_in_and_keeps_its_date(self):
        found = chronology.dossier(BASE + "48-eighth-after-pentecost", provider="gpt")
        element = next(e for e in found.elements if "Ps.17.28" in e.loci)
        claims = tuple(c for c in element.claims if c.relation == "utterance")
        spoken = element._replace(claims=claims, publication_claims=claims)
        caption = corpus.OrientationContext(
            (corpus.Span("vulgate", "Ps", 17, 28, 32),),
            "David sings of deliverance from Saul", ("bible:douay-rheims:Ps.17.1",),
            "The title names Saul among David’s enemies.")

        def opening(context):
            passage = found._replace(elements=(spoken,), orientation_contexts=(context,),
                                     profile_comparisons=(), anchor_contexts=())
            row = chronology.orientation_rows(passage, chronology.ORIENTATION_V4)[0]
            self.assertEqual(row.group.relation, "utterance")
            return row

        original = opening(caption)
        dated = opening(caption._replace(dated_occasion=True))
        self.assertFalse(original.context_label)
        self.assertEqual(dated.context_label, caption.label)
        self.assertIn(caption.sources[0], dated.context_sources)
        self.assertEqual(chronology.orientation_date(original), chronology.orientation_date(dated))

    def test_attestation_keeps_its_passage_caption_and_witness_date(self):
        document = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                    "propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b")
        found = chronology.dossier(document, provider="gpt")
        caption = corpus.OrientationContext(
            (corpus.Span("vulgate", "Gen", 15, 1, 6),),
            "God promises Abram descendants", ("bible:douay-rheims:Gen.15.5",),
            "The Lord tells Abram to count the stars.")
        found = found._replace(orientation_contexts=(caption,))
        rows = chronology.orientation_rows(found, chronology.ORIENTATION_V4)
        witness = next(row for row in rows if row.passages[0].loci[0] == "Gen.15.1")
        self.assertEqual(witness.group.relation, "textual-attestation")
        self.assertEqual(witness.context_label, caption.label)
        self.assertEqual(witness.context_sources, caption.sources)
        self.assertIn("1598", chronology.orientation_date(witness))
        self.assertFalse(any(row.context_label for row in rows
                             if row.passages[0].loci[0] == "Gen.21.1"))

    def test_different_undated_episodes_and_appointed_forms_keep_their_identity(self):
        other = chronology.dossier(BASE + "66-resumed-fifth-after-epiphany", provider="gpt")
        a = self.found.element("gospel")._replace(key="gospel-long")
        b = other.element("gospel")._replace(key="gospel-short")
        # Exercise the undated-context interface even after this episode gains
        # sourced chronology in the live corpus.
        b = b._replace(claims=tuple(c for c in b.claims if c.relation != "narrated-event"),
                       publication_claims=tuple(c for c in b.publication_claims
                                                if c.relation != "narrated-event"))
        found = self.found._replace(elements=(a, b), profile_comparisons=())
        events = [r for r in chronology.orientation_rows(found) if r.group.relation == "narrated-event"]
        self.assertEqual(len(events), 2)
        self.assertTrue(any("Beatitudes" in row.context_label for row in events))
        self.assertTrue(any("tells the parable" in row.context_label for row in events))
        same = found._replace(elements=(a, a._replace(key="gospel-short")))
        events = [r for r in chronology.orientation_rows(same) if r.group.relation == "narrated-event"]
        self.assertEqual(len(events), 2)
        self.assertEqual({r.passages[0].element_key for r in events}, {"gospel-long", "gospel-short"})
        self.assertEqual(len({r.context_label for r in events}), 1)

    def test_palm_gospels_and_passion_forms_retain_their_own_events(self):
        for key in ("entrance-mark", "entrance-john", "passion-long", "passion-short"):
            self.assertTrue(chronology._gospel_pericope(key, chronology.ORIENTATION_V4))
        self.assertFalse(chronology._gospel_pericope("simple-entrance", chronology.ORIENTATION_V4))
        self.assertIn(("passion-long", "passion-short"), chronology.GOSPEL_FORM_PAIRS)

    def test_nested_gospel_forms_share_only_their_common_answers(self):
        document = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                    "propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b")
        found = chronology.dossier(document, provider="gpt")
        rows = chronology.orientation_rows(found, chronology.ORIENTATION_V4)
        shared = [r for r in rows if any(p.element_key == "gospel-short" for p in r.passages)]
        self.assertTrue(shared)
        for row in shared:
            long, short = row.passages
            self.assertEqual((long.element_key, short.element_key), ("gospel-long", "gospel-short"))
            self.assertIn(long.name, row.passage_display)
            self.assertIn(short.name, row.passage_display)
            self.assertLessEqual(set(short.loci), set(long.loci))
        events = [r for r in shared if r.group.relation == "narrated-event"]
        self.assertEqual([r.passages[1].loci for r in events],
                         [("Luke.2.22",), ("Luke.2.39", "Luke.2.40")])
        self.assertEqual(events[-1].passage_display.count("Luke 2:39–40"), 1)
        # A disagreement about the episode must keep all the answers separate.
        altered = found.element("gospel-short")
        altered = altered._replace(claims=tuple(c for c in altered.claims if c.relation != "narrated-event"))
        changed = found._replace(elements=(found.element("gospel-long"), altered))
        rows = chronology.orientation_rows(changed, chronology.ORIENTATION_V4)
        self.assertTrue(all(len(row.passages) == 1 for row in rows if "Luke.2.22" in row.passages[0].loci))

    def test_every_orientation_consumer_has_ordered_disjoint_passages_and_complete_evidence(self):
        manifests = [p for p in ROOT.glob("src/*/liturgy/**/proper-components.toml")
                     if tomllib.loads(p.read_text()).get("chronology_presentation")]
        self.assertGreaterEqual(len(manifests), 10)
        for path in manifests:
            provider = path.relative_to(ROOT / "src").parts[0]
            document = str(path.parent.relative_to(ROOT / "src" / provider))
            with self.subTest(provider=provider, document=document):
                found = chronology.dossier(document, provider=provider)
                self.assertIn(found.presentation, chronology.SHARED_TABLE_PRESENTATIONS)
                projection = chronology.annotations(found)
                rows = projection.orientation_rows
                # Derive the expected content from the appointments and queried
                # evidence, independently of the presentation's grouping.
                expected_loci = Counter((e.key, locus) for e in found.elements for locus in e.loci)
                visible_loci = Counter((p.element_key, locus) for row in rows if row.passage_start
                                       for p in row.passages for locus in p.loci)
                self.assertEqual(visible_loci, expected_loci)
                order = [min(chronology._locus_order(locus) for p in row.passages for locus in p.loci)
                         for row in rows if row.passage_start]
                self.assertEqual(order, sorted(order))
                for row in rows:
                    if len(row.passages) != 1:
                        self.assertEqual(projection.presentation, chronology.ORIENTATION_V4)
                        pair = {p.element_key: p.loci for p in row.passages}
                        long, short = next((a, b) for a, b in chronology.GOSPEL_FORM_PAIRS if a in pair)
                        self.assertEqual(set(pair), {long, short})
                        self.assertLess(set(found.element(short).loci), set(found.element(long).loci))
                        self.assertLessEqual(set(pair[short]), set(pair[long]))
                for index, row in enumerate(rows):
                    if not row.passage_start:
                        self.assertEqual(row.passages, rows[index - 1].passages)
                    if not row.passage_end:
                        self.assertEqual(row.passages, rows[index + 1].passages)
                fact = lambda key, locus, c: (key, locus, c.subject, c.relation,
                                              c.profile, c.disposition, c.label)
                # A subject whose dates the corpus admits only by an unqualified
                # reporting exception is withheld as a pending row, not printed.
                withheld = {(e.key, r.locus, c.relation) for e in found.elements for c in e.claims
                            for r in c.reaches if c.reporting_exception and not c.orientation_qualification}
                pending = {(p.element_key, locus, row.group.relation) for row in rows
                           if row.group.status == chronology.QUALIFICATION_PENDING
                           for p in row.passages for locus in p.loci}
                self.assertEqual(pending, withheld)
                expected = Counter(fact(e.key, r.locus, c) for e in found.elements
                                   for c in e.claims for r in c.reaches
                                   if (e.key, r.locus, c.relation) not in withheld)
                actual = Counter(fact(p.element_key, locus, c) for row in rows
                                 if not row.group.requested_profile and not row.group.anchor_context
                                 for p in row.passages for locus in p.loci for c in row.group.claims)
                self.assertEqual(actual, expected)
                expected_comparisons = Counter((comparison.requested_profile, *fact(comparison.element_key, r.locus, c))
                                               for comparison in found.profile_comparisons
                                               for c in comparison.claims for r in c.reaches)
                actual_comparisons = Counter((row.group.requested_profile, *fact(p.element_key, locus, c))
                                             for row in rows if row.group.requested_profile
                                             for p in row.passages for locus in p.loci for c in row.group.claims)
                self.assertEqual(actual_comparisons, expected_comparisons)

    def test_last_sunday_keeps_psalm_occasions_beside_collection_composition(self):
        found = chronology.dossier(BASE + "68-twenty-fourth-and-last-after-pentecost",
                                   provider="gpt")._replace(presentation=chronology.ORIENTATION_V3)
        projected = chronology.annotations(found)
        rows = chronology.compact_orientation_rows(projected)
        table = chronology.render_orientation_table(projected)
        for element, loci in (("gradual", ("Ps.43.8", "Ps.43.9")),
                              ("introit", ("Ps.84.2",))):
            with self.subTest(element=element):
                passage = [r for r in rows if r.passages[0].element_key == element
                           and r.passages[0].loci == loci]
                self.assertEqual([r.group.relation for r in passage],
                                 ["historical-setting", "composition"])
                occasion, composition = passage
                self.assertEqual(occasion.group.claims, ())
                self.assertEqual(chronology.orientation_date(occasion), "Occasion date unresolved")
                self.assertIn(occasion.key, table)
                self.assertEqual(composition.group.claims[0].subject,
                                 "composition.psalms-of-the-sons-of-korah")
                self.assertEqual(chronology.orientation_date(composition, compact=True),
                                 "c. 740–536 B.C. (Korahite collection estimate)")
                self.assertTrue(occasion.passage_start)
                self.assertTrue(composition.passage_end)

    def test_last_sunday_olivet_discourse_has_its_own_qualified_date(self):
        found = chronology.dossier(BASE + "68-twenty-fourth-and-last-after-pentecost",
                                   provider="gpt")._replace(presentation=chronology.ORIENTATION_V3)
        projected = chronology.annotations(found)
        rows = [r for r in chronology.compact_orientation_rows(projected)
                if r.passages[0].element_key == "gospel"]
        self.assertEqual([r.group.relation for r in rows],
                         ["narrated-event", "composition", "composition"])
        event, semitic, greek = rows
        loci = tuple(f"Matt.24.{verse}" for verse in range(15, 36))
        for row in rows:
            self.assertEqual(row.passages[0].loci, loci)
        subject = chronology.orientation_subject(event, presentation=chronology.ORIENTATION_V3)
        self.assertIn("Narrated event: Jesus foretells", subject)
        self.assertEqual(event.setting_label, "Mount Olivet by narrative continuity")
        self.assertIn("bible:douay-rheims:Matt.24.3", event.context_sources)
        claim, = event.group.claims
        self.assertEqual(claim.subject, "life-of-christ.prophecies-on-mount-olivet")
        maas = ("passage.catholic-encyclopedia.volume-8.new-york-1910."
                "maas-ninth-journey-olivet-prophecies")
        self.assertIn(maas, claim.sources)
        self.assertEqual(claim.label, "February, A.U.C. 782- Passover, 782")
        self.assertEqual({(reach.locus, reach.scope, reach.inherited) for reach in claim.reaches},
                         {(locus, "Matt.24.3-35", False) for locus in loci})
        self.assertEqual(chronology.orientation_date(event, compact=True),
                         "A.D. 29 (derived; Maas's chronology)")
        self.assertIn(event.key, chronology.render_orientation_table(projected))
        self.assertEqual({c.subject for c in semitic.group.claims}, {"composition.gospel-of-matthew"})
        self.assertEqual(semitic.group.requested_profile, "")
        self.assertEqual(greek.group.requested_profile, "catholic-critical-v1")
        greek_claim, = greek.group.claims
        self.assertEqual(greek_claim.subject, "critical.gospel-of-matthew")
        nabre = ("passage.united-states-conference-of-catholic-bishops.new-american-bible-revised-edition."
                 "english-usccb-web-2026-09-21.matthew-introduction")
        self.assertIn(nabre, greek_claim.sources)
        for claim in (*semitic.group.claims, greek_claim):
            self.assertEqual({(reach.locus, reach.scope, reach.inherited) for reach in claim.reaches},
                             {(locus, "Matt", True) for locus in loci})
        self.assertEqual({c.relation for c in found.element("gospel").claims},
                         {"narrated-event", "composition"})

    def test_composition_cannot_hide_a_different_final_formation_subject(self):
        found = chronology.dossier(BASE + "68-twenty-fourth-and-last-after-pentecost",
                                   provider="gpt")._replace(presentation=chronology.ORIENTATION_V3)
        projected = chronology.annotations(found)
        rows = [r for r in chronology.compact_orientation_rows(projected)
                if r.passages[0].element_key == "introit"
                and r.passages[0].loci[0].startswith("Jer.")]
        self.assertEqual([r.group.relation for r in rows], ["composition", "final-formation"])
        self.assertNotEqual(rows[0].group.claims[0].subject, rows[1].group.claims[0].subject)
        table = chronology.render_orientation_table(projected)
        for row in rows:
            self.assertIn(row.key, table)

    def test_last_sunday_web_table_retains_occasions_and_olivet_date(self):
        found = chronology.dossier(BASE + "68-twenty-fourth-and-last-after-pentecost",
                                   provider="gpt")._replace(presentation=chronology.ORIENTATION_V3)
        projected = chronology.annotations(found)
        web = load_tool("web-edition")
        expanded, cells = web.expand_chronology_annotations(
            chronology.render_orientation_table(projected),
            chronology.render_annotations_tex(projected))
        self.assertNotIn(r"\chronologyorientationrow", expanded)
        rows = [cells[index:index + 3] for index in range(0, len(cells), 3)]
        self.assertEqual(len(rows), 16)
        self.assertEqual(sum("Occasion date unresolved" in row[2] for row in rows), 4)
        self.assertEqual(sum(":" in row[0] for row in rows), 8)
        for element in ("Alleluia", "Offertory"):
            psalm = next(index for index, row in enumerate(rows)
                         if f"{element}: Ps. 129:1--2 (Vg.; Heb. 130)" in row[0])
            self.assertEqual(rows[psalm][1:], ["Historical setting", "Occasion date unresolved"])
            self.assertEqual(rows[psalm + 1][1:], ["Composition: David after his sin (proposed)",
                                                  "Disputed: Possibly after David's sin"])
        gospel = next(index for index, row in enumerate(rows) if "Gospel:" in row[0])
        self.assertIn("Mount Olivet", rows[gospel][1])
        self.assertIn("Narrated event: Jesus foretells", rows[gospel][1])
        self.assertEqual(rows[gospel][2], "A.D.~29 (derived; Maas's chronology)")
        self.assertEqual(rows[gospel + 1][1:],
                         ["Composition: Putative Semitic Matthew; associated with Palestine in Eusebius",
                          "Proposals span c.~A.D.~40--68"])
        self.assertEqual(rows[gospel + 2][1:],
                         ["Composition, Catholic critical comparison: Greek Matthew; Antioch suggested",
                          "Post-A.D.~70 date"])

    def test_context_does_not_supply_a_date_or_borrow_an_uncovered_passage(self):
        event = next(r for r in self.projection.orientation_rows if r.group.relation == "narrated-event")
        self.assertEqual(chronology.orientation_date(event), "Date unresolved")
        self.assertTrue(event.context_sources)
        gospel = self.found.element("gospel")
        extended = self.found._replace(elements=(gospel._replace(loci=gospel.loci + ("Matt.5.13",)),))
        events = [r for r in chronology.orientation_rows(extended) if r.group.relation == "narrated-event"]
        self.assertEqual(len(events), 2)
        self.assertEqual(sum(not r.context_label for r in events), 1)

    def test_short_caption_is_selected_by_the_whole_appointment(self):
        gospel = self.found.element("gospel")
        first, second = gospel.loci[:2]
        point = corpus.parse_locus(first)
        short_scope = corpus.Span("vulgate", point.token, point.chapter, point.verse, point.verse)
        broad_scope = short_scope._replace(last=corpus.parse_locus(second).verse)
        short = corpus.OrientationContext((short_scope,), "Short appointment", ("short-source",), "Short scope", True)
        broad = corpus.OrientationContext((broad_scope,), "Long appointment", ("long-source",), "Long scope")
        for loci, expected in [((first,), short), ((first, second), broad)]:
            with self.subTest(loci=loci):
                found = self.found._replace(elements=(gospel._replace(loci=loci),), orientation_contexts=(short, broad))
                rows = chronology.orientation_rows(found, chronology.ORIENTATION_V3)
                captions = [(row.context_label, row.context_sources) for row in rows if row.context_label]
                self.assertEqual(captions, [(expected.label, expected.sources)])

    def test_complete_psalm_caption_leaves_a_shorter_antiphon_alone(self):
        gospel = self.found.element("gospel")
        psalm = corpus.Span("vulgate", "Ps", 46, 2, 10)
        caption = corpus.OrientationContext(
            (psalm,), "The ascent", ("source",), "The whole psalm", whole_passage=True,
            exact_passage=True)
        whole = tuple(f"Ps.46.{n}" for n in range(2, 11))
        for loci, expected in [(whole, True), (whole[:1], False),
                               (whole[:4] + whole[5:], False), (whole[::-1], True)]:
            with self.subTest(loci=loci):
                found = self.found._replace(elements=(gospel._replace(loci=loci),),
                                            orientation_contexts=(caption,))
                contexts, _ = chronology._orientation_contexts_by_locus(found)
                self.assertEqual(len(contexts), len(loci) if expected else 0)

    def test_exact_caption_requires_an_explicit_whole_passage(self):
        for whole, exact in [(True, "yes"), (False, True)]:
            row = dict(scope=dict(book="Ps", chapter=46, first=2, last=10), label="Test",
                       basis="Test", sources=["test"], exact_passage=exact, whole_passage=whole)
            with mock.patch.object(corpus, "_document", return_value={"contexts": [row]}):
                with self.assertRaisesRegex(corpus.ChronologyError, "exact_passage"):
                    corpus._load_orientation_contexts(corpus.CORPUS_ROOT, corpus._canon_books())

    def test_prologue_verse_cannot_split_the_joined_acclamation(self):
        gospel = self.found.element("gospel")
        for verses, label in (
            ((17,), "John contrasts the law"),
            ((15, 16, 17, 18), "John contrasts the law"),
            ((17, 41), "Andrew announces the Messiah"),
        ):
            with self.subTest(verses=verses):
                element = gospel._replace(loci=tuple(f"John.1.{v}" for v in verses))
                found = self.found._replace(elements=(element,))
                contexts, _ = chronology._orientation_contexts_by_locus(found)
                self.assertTrue(contexts[gospel.key, "John.1.17"].label.startswith(label))
                if 41 in verses:
                    self.assertEqual(contexts[gospel.key, "John.1.17"], contexts[gospel.key, "John.1.41"])

    def test_psalm_144_caption_follows_the_appointed_verses(self):
        ordinary = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                    "propers/temporal/pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a")
        for document, verses, label in (
            (BASE + "09-most-holy-name-of-jesus", (21,),
             "The singer praises the Lord and calls all flesh to bless his holy name"),
            (BASE + "04-fourth-sunday-of-advent", (18, 21),
             "The Lord is near those who call on him in truth"),
            (ordinary, (2, 3, 8, 9, 17, 18), ""),
        ):
            with self.subTest(document=document):
                found = chronology.dossier(document, provider="gpt")
                rows = chronology.orientation_rows(found, chronology.ORIENTATION_V4)
                settings = [(r.passages[0].loci, r.context_label) for r in rows
                            if r.group.relation == "historical-setting"
                            and r.passages[0].loci[0].startswith("Ps.144.")]
                self.assertEqual(settings, [(tuple(f"Ps.144.{v}" for v in verses), label)])

    def test_vigil_stops_before_the_birth_and_keeps_the_tribes_in_the_gradual(self):
        vigil = chronology.dossier(BASE + "05-vigil-of-the-nativity", provider="gpt")
        rows = chronology.orientation_rows(vigil, chronology.ORIENTATION_V4)
        events = [r for r in rows if r.group.relation == "narrated-event"
                  and r.passages[0].element_key == "gospel"]
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].passages[0].loci, tuple(f"Matt.1.{v}" for v in range(18, 22)))
        self.assertIn("Joseph in a dream", events[0].context_label)
        self.assertEqual(chronology.orientation_date(events[0]), "Date unresolved")
        self.assertIn("bible:douay-rheims:Matt.1.20", events[0].context_sources)
        gradual = next(r for r in rows if r.group.relation == "historical-setting"
                       and r.passages[0].loci == ("Ps.79.3",))
        self.assertIn("shine forth before Ephraim, Benjamin and Manasses", gradual.context_label)
        self.assertIn("save Israel", gradual.context_label)
        for verse in range(18, 26):
            claims = corpus.chronology(f"Matt.1.{verse}").assertions
            self.assertEqual(any(a.relation == "narrated-event" for a in claims), verse == 25)

    def test_nativity_events_have_distinct_descriptions_and_the_same_disputed_dates(self):
        christmas = chronology.dossier(BASE + "06-nativity-of-the-lord", provider="gpt")
        rows = chronology.orientation_rows(christmas, chronology.ORIENTATION_V4)
        night, dawn = [r for r in rows if r.group.relation == "narrated-event"
                       and r.passages[0].loci[0].startswith("Luke.2.")]
        self.assertIn("Mary gives birth in Bethlehem", night.context_label)
        self.assertIn("shepherds find the child in Bethlehem", dawn.context_label)
        for row, verse in ((night, 7), (dawn, 16)):
            self.assertEqual(row.group.status, "disputed")
            self.assertIn(f"bible:douay-rheims:Luke.2.{verse}", row.context_sources)
            self.assertNotIn("Christian referent", row.setting_label)
        self.assertEqual(chronology.orientation_date(night), chronology.orientation_date(dawn))
        psalm = next(r for r in rows if r.group.relation == "prophetic-referent"
                     and r.group.claims[0].subject == "life-of-christ.nativity")
        self.assertIn("Christian referent", psalm.setting_label)
        self.assertFalse(psalm.context_label)

    def test_dated_occasion_is_explicit(self):
        raw = dict(scope=dict(book="Luke", chapter=2, first=15, last=20),
                   dated_occasion="true", label="Test", basis="Test", sources=["test"])
        with mock.patch.object(corpus, "_document", return_value={"contexts": [raw]}):
            with self.assertRaisesRegex(corpus.ChronologyError, "dated_occasion must be a boolean"):
                corpus._load_orientation_contexts(corpus.CORPUS_ROOT, corpus._canon_books())

    def test_v4_distinguishes_the_psalm_number_from_the_verse_division(self):
        psalm = chronology.Citation("Psalm 2:13", "Psalms", "vulgate", (((2, 13, ""), (2, 13, "")),))
        self.assertEqual(chronology._passage_display_v4("Entrance", (psalm,)),
                         "Entrance: Ps. 2:13 (Vg.; Heb. 2)")
        self.assertEqual(chronology._passage_display_v3("Entrance", (psalm,)),
                         "Entrance: Ps. 2:13 (Vg./Heb.)")

    def test_epistle_dates_preserve_the_disagreements_in_the_apparatus(self):
        units = corpus.load().units

        def claims(letter):
            return [c for c in units["composition.epistle-to-" + letter].claims
                    if c.profile == "catholic-traditional-v1"]

        romans = claims("the-romans")
        galatians = claims("the-galatians")
        for letters in (romans, galatians):
            self.assertEqual({c.disposition for c in letters}, {"disputed"})
        self.assertEqual({c.date.begin.year for c in romans
                          if c.date.label == "the year fifty-seven or fifty-eight"}, {57, 58})
        self.assertEqual({c.date.anchor for c in galatians if c.date.relative},
                         {"life-of-christ.ascension", "apostolic-age.council-of-jerusalem"})
        self.assertTrue({55, 56, 58} <= {c.date.begin.year for c in galatians if c.date.begin})
        titus, = [c for c in claims("titus") if c.disposition == "preferred"]
        self.assertEqual(titus.date.anchor, "life-of-christ.ascension")
        self.assertIn("Catalogue", titus.note)
        hebrews, = [c for c in claims("the-hebrews") if c.disposition == "preferred"]
        self.assertEqual((hebrews.date.precision, hebrews.date.begin.year), ("approximate-year", 63))
        self.assertIn("index", hebrews.note)
        self.assertIn("Prat’s reconstruction", {c.orientation_qualification for c in claims("titus")})
        john, = units["critical.gospel-of-john.final-editing"].claims
        self.assertEqual(john.orientation_qualification, "probable date")

    def test_overlapping_selections_can_never_both_match_an_exact_caption(self):
        def load(second):
            rows = [dict(scope=dict(book="Ps", chapter=18, first=first, last=last),
                         whole_passage=True, exact_passage=exact, label="Test",
                         basis="Test", sources=["test"])
                    for first, last, exact in [(9, 12, False), (*second, True)]]
            with mock.patch.object(corpus, "_document", return_value={"contexts": rows}):
                return corpus._load_orientation_contexts(corpus.CORPUS_ROOT, corpus._canon_books())

        self.assertEqual(len(load((8, 11))), 2)
        with self.assertRaisesRegex(corpus.ChronologyError, "overlapping orientation"):
            load((9, 12))

    def test_whole_passage_captions_require_strict_nesting(self):
        def load(*ranges):
            rows = [dict(scope=dict(book="Ps", chapter=144, first=first, last=last),
                         whole_passage=True, label="Test", basis="Test", sources=["test"])
                    for first, last in ranges]
            with mock.patch.object(corpus, "_document", return_value={"contexts": rows}):
                return corpus._load_orientation_contexts(corpus.CORPUS_ROOT, corpus._canon_books())

        broad, narrow = (18, 21), (21, 21)
        self.assertEqual(load(broad, narrow), load(narrow, broad))
        self.assertEqual(load(broad, narrow)[0].scope[0].first, 21)
        for other in (broad, (17, 18)):
            with self.subTest(other=other), self.assertRaisesRegex(corpus.ChronologyError, "overlapping"):
                load(broad, other)

    def test_scoped_contexts_cover_undated_psalms_and_dated_writings(self):
        found = chronology.dossier(BASE + "02-second-sunday-of-advent", provider="gpt")
        rows = chronology.orientation_rows(found, chronology.ORIENTATION_V3)
        by_locus = {row.passages[0].loci[0]: row for row in rows if row.context_label}
        for locus in ("Ps.49.2", "Ps.79.2", "Ps.84.7", "Ps.121.1"):
            with self.subTest(locus=locus):
                row = by_locus[locus]
                self.assertEqual(row.group.relation, "historical-setting")
                self.assertFalse(row.group.claims)
                self.assertIn("bible:douay-rheims:" + locus, row.context_sources)
        for locus, relation in (("Bar.4.36", "final-formation"), ("Rom.15.4", "composition"),
                                ("Is.30.30", "traditional-attribution")):
            with self.subTest(locus=locus):
                row = by_locus[locus]
                self.assertEqual(row.group.relation, relation)
                self.assertTrue(row.group.claims)
                self.assertIn(row.context_label, chronology.orientation_subject(row, chronology.ORIENTATION_V3))
        self.assertFalse(any(row.group.relation == "prophetic-referent" for row in rows
                             if "Ps.49.3" in row.passages[0].loci))

    def test_strict_subrange_comparison_partitions_the_default_passage(self):
        found = chronology.dossier(BASE + "61-twenty-first-after-pentecost", provider="claude")
        gospel = found.element("gospel")
        first = gospel.loci[0]
        comparison = next(c for c in found.profile_comparisons if c.element_key == gospel.key)
        comparison = comparison._replace(claims=tuple(c._replace(
            reaches=tuple(r for r in c.reaches if r.locus == first)) for c in comparison.claims))
        found = found._replace(elements=(gospel,), profile_comparisons=(comparison,), anchor_contexts=())
        rows = chronology.orientation_rows(found)
        visible = Counter(locus for row in rows if row.passage_start for p in row.passages for locus in p.loci)
        self.assertEqual(visible, Counter(gospel.loci))
        self.assertEqual([p.loci for r in rows if r.group.requested_profile for p in r.passages], [(first,)])
        expected = Counter((c.subject, r.locus, c.label) for c in gospel.claims for r in c.reaches)
        actual = Counter((c.subject, locus, c.label) for row in rows if not row.group.requested_profile
                         for c in row.group.claims for p in row.passages for locus in p.loci)
        self.assertEqual(actual, expected)

    def test_strict_subrange_anchor_and_comparison_partition_each_other(self):
        found = chronology.dossier(BASE + "61-twenty-first-after-pentecost", provider="claude")
        gospel = found.element("gospel")
        first, second = gospel.loci[:2]
        comparison = next(c for c in found.profile_comparisons if c.element_key == gospel.key)
        comparison = comparison._replace(claims=tuple(c._replace(
            reaches=tuple(r for r in c.reaches if r.locus == first)) for c in comparison.claims))
        template = chronology.dossier(BASE + "60-twentieth-after-pentecost", provider="gpt").anchor_contexts[0]
        # This fixture exercises projection coverage independently of research
        # policy: a two-verse anchor crosses a one-verse comparison boundary.
        reaches = tuple(r for c in gospel.claims[:1] for r in c.reaches if r.locus in (first, second))
        anchor = template._replace(element_key=gospel.key, parent=template.parent._replace(reaches=reaches))
        found = found._replace(elements=(gospel,), profile_comparisons=(comparison,), anchor_contexts=(anchor,))
        rows = chronology.orientation_rows(found)
        visible = Counter(locus for row in rows if row.passage_start for p in row.passages for locus in p.loci)
        self.assertEqual(visible, Counter(gospel.loci))
        anchors = [row for row in rows if row.group.anchor_context]
        self.assertEqual([p.loci for row in anchors for p in row.passages], [(first,), (second,)])
        for row in anchors:
            self.assertEqual(tuple(c.label for c in row.group.claims), tuple(c.claim.label for c in anchor.candidates))

    def test_middle_comparison_does_not_pull_later_verses_ahead_of_its_passage(self):
        found = chronology.dossier(BASE + "61-twenty-first-after-pentecost", provider="claude")
        gospel = found.element("gospel")
        middle = gospel.loci[len(gospel.loci) // 2]
        comparison = next(c for c in found.profile_comparisons if c.element_key == gospel.key)
        comparison = comparison._replace(claims=tuple(c._replace(
            reaches=tuple(r for r in c.reaches if r.locus == middle)) for c in comparison.claims))
        rows = chronology.orientation_rows(found._replace(
            elements=(gospel,), profile_comparisons=(comparison,), anchor_contexts=()))
        visible = [locus for row in rows if row.passage_start for p in row.passages for locus in p.loci]
        self.assertEqual(visible, sorted(gospel.loci, key=chronology._locus_order))
        self.assertEqual(sum(row.passage_start for row in rows), 3)

    def test_numbering_parts_and_era_typography_preserve_the_named_system(self):
        cite = chronology.Citation("Psalm 24:1bc-2", "Psalms", "hebrew",
                                   (((24, 1, "bc"), (24, 2, "")),))
        self.assertIn("Ps. 24:1bc–2 (Heb.; Vg. 23)", chronology._passage_display_v3("Psalm", (cite,)))
        # An adapted citation keeps its "Cf." and spells its book as any other.
        adapted = chronology.Citation("Cf. Psalm 33:11", "Psalms", "vulgate", (((33, 11, ""), (33, 11, "")),))
        self.assertEqual(chronology._passage_display_v3("Psalm", (adapted,)),
                         "Psalm: Cf. Ps. 33:11 (Vg.; Heb. 34)")
        adapted = chronology.Citation("Cf. Ephesians 1:17-18", "Ephesians", "", (((1, 17, ""), (1, 18, "")),))
        self.assertEqual(chronology._passage_display_v3("Alleluia Verse", (adapted,)),
                         "Alleluia Verse: Cf. Eph. 1:17–18")
        rendered = chronology.render_annotations_tex(self.projection)
        self.assertIn("Proposals span c.~A.D.~40--68", rendered)
        self.assertIn("221--204 B.C.", rendered)
        self.assertIn("c.~1060 B.C. (flight from Saul; Haydock edition reporting Ussher)", rendered)
        self.assertIn("{A. M. 2944, A. C. 1060}", rendered)
        self.assertIn("Composition: Putative Semitic Matthew", rendered)
        # Source wording remains sealed, not rewritten to match typography.
        claim = next(c for row in self.projection.orientation_rows for c in row.group.claims
                     if c.subject == "composition.book-of-wisdom")
        self.assertIn("{" + chronology.tex_escape(claim.label) + "}", rendered)

    def test_settings_are_sourced_and_bound_to_their_date_relation(self):
        found = chronology.dossier(BASE + "61-twenty-first-after-pentecost", provider="claude")
        rows = chronology.orientation_rows(found)
        by_subject = {r.group.claims[0].subject: r for r in rows if r.group.claims}
        for subject, phrase in (
                ("composition.book-of-esther", "story at Susa; writing in Persia conjectured"),
                ("critical.book-of-job", "story in Hus; writing site unspecified"),
                ("composition.epistle-to-the-ephesians", "Rome or Caesarea"),
                ("critical.gospel-of-matthew", "Antioch suggested")):
            row = by_subject[subject]
            self.assertIn(phrase, chronology.orientation_subject(row, found.presentation))
            self.assertTrue(row.context_sources)
        event = next(r for r in rows if r.group.relation == "narrated-event")
        self.assertIn("Capharnaum by narrative continuity", event.context_label)
        self.assertEqual(chronology.orientation_date(event), "Date unresolved")
        # A place bound to a traditional composition claim must not migrate to
        # a different profile's subject or to an event in the same appointment.
        self.assertNotIn("Rome", by_subject["critical.ephesians-later-disciple"].setting_label)
        self.assertNotIn("Palestine", event.setting_label)
        changed = dict(found.orientation_settings)
        key = "composition.book-of-esther"
        changed[key] = changed[key]._replace(relation="narrated-event")
        mismatch = next(r for r in chronology.orientation_rows(found._replace(orientation_settings=changed))
                        if r.group.claims and r.group.claims[0].subject == key)
        self.assertEqual(mismatch.setting_label, "")

    def test_gate_refuses_reordered_augmented_and_inline_tables(self):
        preflight = load_tool("check-content-preflight")
        leaf = ROOT / "src/gpt" / self.found.document
        path = leaf / chronology.ORIENTATION_TABLE_RECORD
        table = chronology.render_orientation_table(self.projection)
        check = lambda p, text: preflight._orientation_tables(
            {p: preflight.active_tex(text)}, self.found, leaf, required=True)[0]
        self.assertEqual(check(path, table), [])
        partial = self.projection._replace(has_partial_comparisons=True)
        with mock.patch.object(chronology, "annotations", return_value=partial):
            comparison_table = chronology.render_orientation_table(partial)
            self.assertEqual(check(path, comparison_table), [])
            self.assertTrue(check(path, comparison_table.replace(r"\end{chronologycomparisontable}",
                                                                 r"\end{chronologysharedtable}")))
        lines = table.splitlines()
        first = next(i for i, line in enumerate(lines) if line.startswith(r"\chronologyorientationrow"))
        lines[first], lines[first + 1] = lines[first + 1], lines[first]
        self.assertTrue(check(path, "\n".join(lines)))
        self.assertTrue(check(path, table.replace("}{}", "}{Additional context.}", 1)))
        self.assertTrue(check(leaf / "sections/forged.tex", table))

    def test_display_metadata_rejects_dates_overlap_and_unknown_subjects(self):
        scratch = ROOT / ".scratch/chronology-lane"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as directory:
            root = Path(directory)
            path = root / "orientation.yaml"
            original = (ROOT / "src/sources/chronology/orientation.yaml").read_text()
            path.write_text(original.replace("Jesus teaches the Beatitudes", "A.D. 30 Jesus teaches the Beatitudes"))
            with self.assertRaisesRegex(corpus.ChronologyError, "without dates"):
                corpus._load_orientation_contexts(root, corpus._canon_books())
            path.write_text(original.replace("chapter: 13, first: 24, last: 30", "chapter: 5, first: 1, last: 12"))
            with self.assertRaisesRegex(corpus.ChronologyError, "overlapping"):
                corpus._load_orientation_contexts(root, corpus._canon_books())
            path.write_text(original)
            with self.assertRaisesRegex(corpus.ChronologyError, "unknown temporal subject"):
                corpus._load_orientation_subject_labels(root, set())
            subjects = set(corpus.load().events) | set(corpus.load().units)
            with self.assertRaisesRegex(corpus.ChronologyError, "unknown temporal subject"):
                corpus._load_orientation_settings(root, set())
            path.write_text(original.replace("story at Susa;", "A.D. 30 story at Susa;"))
            with self.assertRaisesRegex(corpus.ChronologyError, "without dates"):
                corpus._load_orientation_settings(root, subjects)

    def test_review_diff_detects_a_setting_only_change_through_the_real_worker(self):
        scratch = ROOT / ".scratch/proper-table-repair/tests"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as directory:
            root = Path(directory)
            (root / "scripts").symlink_to(ROOT / "scripts", target_is_directory=True)
            data = root / "corpus"
            shutil.copytree(ROOT / "src/sources/chronology", data)
            worker = root / "worker.py"
            worker.write_text(review.WORKER)

            def snapshot():
                run = subprocess.run([sys.executable, str(worker), str(data)],
                                     check=True, capture_output=True, text=True)
                return json.loads(run.stdout)

            before = snapshot()
            path = data / "orientation.yaml"
            path.write_text(path.read_text().replace("Antioch suggested", "Antioch tentatively suggested"))
            after = snapshot()
            for section in ("claims", "profiles", "bindings", "gaps"):
                self.assertEqual(before[section], after[section])
            subject = "critical.gospel-of-matthew"
            setting = after["orientation"]["settings"][subject]
            self.assertEqual(set(setting), {"relation", "label", "sources", "basis"})
            self.assertEqual(setting["label"], "Antioch tentatively suggested")
            with mock.patch.object(review, "load_revision", side_effect=(before, after)):
                result = review.build(ROOT, "before", "after", ("orientation",), "full")
            self.assertEqual(len(result["orientation"]), 1)
            detail = json.loads(result["orientation"][0]["detail"])
            self.assertEqual(detail["before"]["settings"][subject]["label"], "Antioch suggested")
            self.assertEqual(detail["after"]["settings"][subject], setting)


if __name__ == "__main__":
    unittest.main()
