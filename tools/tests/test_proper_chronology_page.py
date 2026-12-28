"""The generated Scriptural Date and Location page: whole, deterministic, honest."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _proper_chronology as wiring  # noqa: E402
import _proper_chronology_page as page  # noqa: E402
import _chronology as corpus  # noqa: E402

ALL_SAINTS = "liturgy/roman-rite/1962/propers/temporal/f02-all-saints"
ROW_POSITION = re.compile(r"(?i)\b(?:first|second|third|fourth|last|next|previous|above|below)\s+rows?\b"
                          r"|\brows?\s+(?:[0-9]+|one|two|three)\b")


class PageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.found, cls.projected, cls.absent = page.projection(ALL_SAINTS, provider="claude")
        cls.section = page.render(cls.projected, document=ALL_SAINTS, variant=page.SECTION)
        cls.sheet = page.render(cls.projected, document=ALL_SAINTS, variant=page.PAGE)

    def test_rendering_is_byte_deterministic(self):
        again = page.projection(ALL_SAINTS, provider="claude")[1]
        self.assertEqual(page.render(again, document=ALL_SAINTS, variant=page.SECTION), self.section)
        self.assertEqual(page.render(again, document=ALL_SAINTS, variant=page.PAGE), self.sheet)

    def test_both_variants_import_the_shared_generated_table_once(self):
        for text in (self.section, self.sheet):
            self.assertTrue(text.startswith("% Generated. Do not edit."))
            self.assertEqual(text.count(f"\\input{{{ALL_SAINTS}/research/chronology-table}}"), 1)
            self.assertEqual(text.count(f"\\input{{{ALL_SAINTS}/research/chronology-annotations}}"), 1)
        self.assertIn("\\zlabel{triptych:concise:chronology:start}", self.sheet)
        self.assertIn("\\zlabel{triptych:concise:chronology:end}", self.sheet)
        self.assertNotIn("\\subsection", self.sheet)

    def test_page_two_closes_its_own_running_head(self):
        # A following starred section would otherwise inherit page 2's head.
        self.assertTrue(self.sheet.rstrip().endswith("\\closerunninghead"))
        self.assertNotIn("\\closerunninghead", self.section)

    def test_notes_are_headed_by_the_tables_own_passage_cells(self):
        heads = re.findall(r"\\textit\{([^{}]*)\}\\par", self.section)
        cells = [wiring._date_tex(wiring.orientation_passage(row))
                 for row in self.projected.orientation_rows if row.passage_start]
        self.assertEqual(heads, cells)

    def test_no_prose_refers_to_a_row_by_position(self):
        for text in (self.section, self.sheet):
            self.assertIsNone(ROW_POSITION.search(text))

    def test_one_book_is_named_one_way(self):
        # The table abbreviates the Apocalypse as "Apoc."; the corpus's
        # subjects call it the Apocalypse. "Revelation" is neither.
        self.assertIn("Apoc. 7:2--12", self.section)
        self.assertNotIn("Revelation", self.section)

    def test_apocalypse_keeps_durands_exception_beside_his_johannine_dates(self):
        row, = [row for row in self.projected.orientation_rows
                if any(c.subject == "composition.apocalypse" for c in row.group.claims)]
        self.assertEqual([(c.date, c.disposition) for c in row.group.claims],
                         [("81 A.D. to 96 A.D.", "disputed"), ("90 A.D. to 100 A.D.", "disputed")])
        compact = wiring.orientation_date(row, compact=True)
        self.assertIn("A.D. 81–96", compact)
        self.assertIn("c. A.D. 90–100 (Durand calls the Apocalypse a possible exception)", compact)
        self.assertIn("from the year 90 to 100 (approximately); except perhaps the Apocalypse", self.section)

    def test_every_dated_candidate_carries_its_raw_label_and_sources(self):
        for row in self.projected.orientation_rows:
            for claim in row.group.claims:
                self.assertIn(wiring.tex_escape(claim.label.strip()), self.section)
        self.assertIn("The Catholic Encyclopedia, Volume 4 (New York, 1908)", self.section)
        self.assertIn("Catholic critical chronology", self.section)
        self.assertIn("No date: the chronology corpus has not yet dated this (research pending).",
                      self.section)

    def test_absent_states_print_no_table_and_no_date(self):
        for reason in ("appointment-input-pending", wiring.NO_CALENDAR_FORMULARY):
            for variant in page.VARIANTS:
                with self.subTest(reason=reason, variant=variant):
                    text = page.render(None, document="x", variant=variant, absent=reason)
                    self.assertNotIn("\\input", text)
                    self.assertIsNone(re.search(r"\b(?:A\.D\.|B\.C\.|A\.M\.)", text))
                    if variant == page.EVIDENCE:
                        # Nothing is dated, so no appendix is printed at all.
                        self.assertNotIn("\\section", text)
                    else:
                        self.assertIn(page.ABSENT[reason], text)

    def test_a_ritual_mass_reports_its_missing_calendar_formulary(self):
        found, projected, absent = page.projection(
            "liturgy/roman-rite/1962/propers/ritual/m01-nuptial-mass", provider="gpt")
        self.assertEqual(page.absent_reason(projected, absent), wiring.NO_CALENDAR_FORMULARY)

    def test_a_proper_without_a_formulary_gets_its_record_and_no_rows(self):
        import _document_types as types
        from document_projections import scriptural_date_location as projection
        document = "liturgy/roman-rite/1962/propers/ritual/m01-nuptial-mass"
        context = types.LeafContext(ROOT, "gpt", document, ROOT / "src/gpt" / document,
                                    "proper-1962", "proper-guide-v1", ("main",), ("sheet", "evidence"))
        files = projection.render(context)
        self.assertEqual(sorted(files), [
            "generated/scriptural-date-location-evidence.tex",
            "generated/scriptural-date-location-sheet.tex",
            wiring.RECORD,
        ])
        self.assertIn(page.ABSENT[wiring.NO_CALENDAR_FORMULARY],
                      files["generated/scriptural-date-location-sheet.tex"])

    def test_a_postconciliar_leaf_without_its_appointment_input_is_pending(self):
        document = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                    "propers/temporal/pc-s26-most-holy-trinity-year-a")
        if (ROOT / "src/gpt" / document / "research/chronology-inputs.toml").is_file():
            self.skipTest("the leaf now has its reviewed appointment input")
        self.assertEqual(page.projection(document, provider="gpt"),
                         (None, None, "appointment-input-pending"))

    def test_a_guide_takes_a_one_page_sheet_and_a_terminal_evidence_appendix(self):
        sheet = page.render(self.projected, document=ALL_SAINTS, variant=page.SHEET)
        evidence = page.render(self.projected, document=ALL_SAINTS, variant=page.EVIDENCE)
        self.assertIn("\\section*{Scriptural Date and Location}", sheet)
        self.assertIn(f"\\input{{{ALL_SAINTS}/research/chronology-table}}", sheet)
        self.assertIn("Evidence for the Scriptural Dates", sheet)
        self.assertNotIn("\\begin{itemize}", sheet)
        self.assertNotRegex(sheet, r"\\(?:zlabel|runninghead)\b")
        self.assertIn("\\section*{" + page.EVIDENCE_HEADING + "}", evidence)
        self.assertNotIn("chronology-table", evidence)
        # The guide's appendix carries the same notes as the study's section.
        notes = lambda text: text[text.index("{\\small\n"):]
        self.assertEqual(notes(evidence), notes(self.section))

    def test_an_unqualified_reporting_exception_is_withheld_not_refused(self):
        found, _, _ = page.projection(
            "liturgy/roman-rite/1962/propers/temporal/48-eighth-after-pentecost", provider="claude")
        # The real Maon setting now has its qualification. Remove it only in
        # this fixture to keep testing the refusal to publish a bare exception.
        without_qualification = lambda claim: (claim._replace(orientation_qualification="")
                                               if claim.reporting_exception else claim)
        found = found._replace(elements=tuple(element._replace(
            claims=tuple(without_qualification(claim) for claim in element.claims),
            publication_claims=tuple(without_qualification(claim) for claim in element.publication_claims))
            for element in found.elements))
        projected = wiring.annotations(found)
        pending = [row for row in projected.orientation_rows
                   if row.group.status == wiring.QUALIFICATION_PENDING]
        self.assertTrue(pending)
        for row in pending:
            self.assertEqual(row.group.claims, ())
            self.assertEqual(wiring.orientation_date(row), "Date pending its source qualification")

    def test_psalm_30_keeps_distinct_flights_before_and_during_davids_reign(self):
        _, projected, _ = page.projection(
            "liturgy/roman-rite/1962/propers/temporal/48-eighth-after-pentecost", provider="claude")
        rows = {row.group.claims[0].subject: row for row in wiring.compact_orientation_rows(projected)
                if row.group.claims and row.group.relation == "historical-setting"
                and any(locus.startswith("Ps.30.") for passage in row.passages for locus in passage.loci)}
        maon = wiring.orientation_date(rows["israel.monarchy.david-in-the-desert-of-maon"], compact=True)
        absalom = wiring.orientation_date(rows["israel.monarchy.david-flight-from-absalom"], compact=True)
        self.assertIn("1059", maon)
        self.assertIn("1024–1023", absalom)
        self.assertNotIn("1025", absalom)
        self.assertIn("Haydock", maon)
        self.assertIn("Ussher", maon)

    def test_source_labels_come_from_the_library(self):
        self.assertEqual(
            page.source_label("bible:douay-rheims:Matt.5.1"),
            "The Holy Bible, Douay-Rheims (Challoner revision), Project Gutenberg eBook 1581, Matt. 5:1")
        self.assertEqual(page.source_label("no.such.source"), "no.such.source")

    def test_eighth_day_has_one_interval_and_two_witnesses(self):
        document = "liturgy/roman-rite/1962/propers/temporal/08-octave-of-nativity"
        _, projected, _ = page.projection(document, provider="gpt")
        row = next(row for row in projected.orientation_rows if row.group.claims
                   and row.group.claims[0].subject == "life-of-christ.circumcision")
        self.assertEqual(wiring.orientation_date(row, compact=True), "On the eighth day from the Nativity")
        note = page._row_note(row, primary=row.group.claims[0].profile, names={}, root=ROOT, reader=True)
        self.assertIn("sources agree", note)
        self.assertIn("after eight days were accomplished", note)
        self.assertIn("Luke 2:21", note)
        self.assertIn("Catholic Encyclopedia", note)
        self.assertEqual([claim.disposition for claim in row.group.claims], ["preferred", "alternate"])

    def test_malachi_keeps_the_three_possibilities_outside_quotation_marks(self):
        document = ("liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/"
                    "propers/temporal/pc-s09-epiphany-of-the-lord-abc-day")
        _, projected, _ = page.projection(document, provider="gpt")
        evidence = page.render(projected, document=document, variant=page.EVIDENCE)
        line = next(line for line in evidence.splitlines() if "The Prophecy of Malachias" in line
                    and "Malachi introduction" in line)
        self.assertNotIn("``a few generations", line)
        self.assertIn("before, during or after", line)
        self.assertIn("445", line)

    def test_final_editing_of_john_quotes_the_qualified_interval(self):
        document = "liturgy/roman-rite/1962/propers/temporal/13-second-after-epiphany"
        _, projected, _ = page.projection(document, provider="gpt")
        evidence = page.render(projected, document=document, variant=page.EVIDENCE)
        self.assertIn("probably dates from between A.D. 90 and 100", evidence)

    def test_haydock_prefaces_catalogue_and_index_have_distinct_loci(self):
        temporal = "liturgy/roman-rite/1962/propers/temporal/"
        for proper, letter, page_no, item, indexed in (
            ("07-sunday-within-octave-of-nativity", "Galatians", 1535, 54, True),
            ("08-octave-of-nativity", "Titus", 1576, 62, False),
            ("08-octave-of-nativity", "Hebrews", 1581, 64, True),
        ):
            with self.subTest(letter=letter):
                document = temporal + proper
                _, projected, _ = page.projection(document, provider="gpt")
                evidence = page.render(projected, document=document, variant=page.EVIDENCE)
                line = next(line for line in evidence.splitlines()
                            if f"Epistle to the {letter}" in line or f"Epistle to {letter}" in line)
                self.assertIn(f"Introduction to {letter}, p. {page_no}", line)
                self.assertIn(f"Catalogue of the Sacred Books, no. {item}", line)
                self.assertEqual("Chronological Index to the New Testament, p. 1660" in line, indexed)

    def test_christmas_vigil_cites_each_haydock_date_at_its_own_location(self):
        document = "liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity"
        _, projected, _ = page.projection(document, provider="gpt")
        evidence = page.render(projected, document=document, variant=page.EVIDENCE)
        self.assertNotIn("Ex. 16:30", evidence)
        for label, location in (
            ("A. M. 2513", "Ex. 16:1"),
            ("the year fifty-seven or fifty-eight", "Introduction to Romans, p. 1478"),
            ("He also writes his epistle to the Romans.", "Chronological Index to the New Testament, p. 1660"),
            ("c.~A.D.~58 (", "Catalogue of the Sacred Books, no. 51"),
        ):
            with self.subTest(label=label):
                self.assertRegex(evidence, re.escape(label) + r"[^()]*Feeney 2014 Memorial Edition, "
                                 + re.escape(location))


class CompactOrientationTests(unittest.TestCase):
    @staticmethod
    def claim(date, precision="interval", label="", **changes):
        claim = wiring.AnnotationClaim(
            "composition.example", "Example", "composition", label or date, "",
            date, precision, "disputed", "catholic-traditional-v1", ("source.example",), ())
        claim = claim._replace(**changes)
        return claim._replace(display_label=wiring._concise_value(claim))

    @staticmethod
    def group(*claims):
        return wiring.AnnotationGroup("composition", "disputed", "", claims)

    def display(self, *claims):
        return wiring._orientation_candidate_display(self.group(*claims), lambda claim: claim.display_label)

    def test_agreement_in_age_preserves_the_rank_of_each_witness(self):
        age = "when he was twelve years old"
        first = self.claim(age, "relative", disposition="preferred", sources=())
        second = self.claim(age.capitalize(), "relative", disposition="alternate", sources=())
        row = wiring.OrientationRow("finding", (), self.group(first, second))
        note = page._row_note(row, primary=first.profile, names={}, root=ROOT, reader=True)
        self.assertIn("sources agree", note)
        self.assertIn("preferred:", note)
        self.assertIn("alternative:", note)
        other = self.claim("after three days", "relative", disposition="alternate", sources=())
        row = row._replace(group=self.group(first, other))
        self.assertIn("answers differ", page._row_note(
            row, primary=first.profile, names={}, root=ROOT, reader=True))

    def test_disconnected_estimates_have_a_labelled_proposal_extent(self):
        value = self.display(
            self.claim("38 A.D. to 45 A.D.", label="about A.D. 38-45"),
            self.claim("40 A.D. to 42 A.D."), self.claim("40 A.D. to 45 A.D."),
            self.claim("60 A.D. to 68 A.D."), self.claim("64 A.D. to 67 A.D."),
            self.claim("about 50 A.D.", "approximate-year"))
        self.assertEqual(value, "Proposals span c. A.D. 38–68")

    def test_a_year_inside_an_interval_is_one_estimate_group(self):
        self.assertEqual(self.display(self.claim("61 A.D.", "year"),
                                      self.claim("61 A.D. to 63 A.D.")),
                         "Proposals span A.D. 61–63")

    def test_psalm_2_keeps_terms_of_office_apart_from_proposed_crucifixion_years(self):
        document = "liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord"
        _, found, _ = page.projection(document, provider="gpt")
        row, = [r for r in found.orientation_rows if r.passages[0].loci == ("Ps.2.1",)
                and r.group.relation == "prophetic-referent"]
        self.assertEqual(row.group.status, "disputed")
        compact = wiring.orientation_date(row, compact=True)
        self.assertIn("Proposals span A.D. 29–30; A.D. 33 (the latest year Howlett considers possible)", compact)
        evidence = page.render(found, document=document, variant=page.EVIDENCE)
        for term in ("A.D. 18–36 (the high priesthood of Caiaphas according to Maas)",
                     "A.D. 26–36 (Pilate’s governorship according to Howlett)"):
            self.assertIn(term, compact)
            self.assertIn(wiring._date_tex(term), evidence)
        for year in (29, 30, 33):
            suffix = " (the latest year Howlett considers possible)" if year == 33 else ""
            self.assertIn(f"A.D.~{year}{suffix} (``the years 29, 30, and 33 to choose between''", evidence)

    def test_zacharias_retains_the_place_and_the_uncertainty_of_the_second_date(self):
        document = "liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord"
        _, found, _ = page.projection(document, provider="gpt")
        evidence = page.render(found, document=document, variant=page.EVIDENCE)
        self.assertIn("reign of Darius in Babylon (520 and 522 B.C.). "
                      "The time of part second is probably toward the end", evidence)

    def test_bc_envelopes_keep_chronological_endpoint_order(self):
        self.assertEqual(self.display(self.claim("650 B.C. to 630 B.C."),
                                      self.claim("640 B.C. to 620 B.C.")),
                         "Proposals span B.C. 650–620")

    def test_distinct_eras_do_not_merge(self):
        self.assertEqual(self.display(
            self.claim("40 A.D.", "year"), self.claim("41 A.D.", "year"),
            self.claim("40 A.M.", "year")), "Proposals span A.D. 40–41; A.M. 40")

    def test_disposition_profile_and_source_qualification_do_not_merge(self):
        first = self.claim("60 A.D. to 65 A.D.")
        for other in (
            self.claim("62 A.D. to 68 A.D.", disposition="preferred"),
            self.claim("62 A.D. to 68 A.D.", profile="catholic-critical-v1"),
            self.claim("62 A.D. to 68 A.D.")._replace(
                display_label="A.D. 62–68 (reported by an identified edition)"),
        ):
            with self.subTest(other=other):
                self.assertNotIn("Proposals span", self.display(first, other))

    def test_duration_spans_and_century_notation_stay_distinct(self):
        for other in (
            self.claim("60 A.D. to 68 A.D.", "range"),
            self.claim("1 A.D. to 100 A.D.", label="first century A.D."),
        ):
            with self.subTest(other=other):
                self.assertNotIn("Proposals span", self.display(
                    self.claim("61 A.D. to 63 A.D."), other))

    def test_distinct_relations_and_gaps_stay_visible_with_their_evidence(self):
        _, found, _ = page.projection(ALL_SAINTS, provider="claude")
        visible = wiring.compact_orientation_rows(found)
        self.assertEqual(visible, found.orientation_rows)
        table = wiring.render_orientation_table(found)
        for row in visible:
            self.assertIn(row.key, table)
        definitions = wiring.render_annotations_tex(found)
        for row in visible:
            if row.passage_start:
                marker = "triptychchronologyorientation@" + row.key
                definition = definitions[definitions.index(marker):].split("\n}", 1)[0]
                self.assertIn(wiring.tex_escape(wiring.orientation_passage(row)), definition)
        evidence = page.render(found, document=ALL_SAINTS, variant=page.EVIDENCE)
        self.assertIn("No date:", evidence)
        payload = wiring.annotation_payload(found)
        self.assertTrue(all(row["displayed"] for row in payload["orientation_rows"]))

    def test_compact_tex_keeps_each_contributing_claim_sealed(self):
        _, found, _ = page.projection(ALL_SAINTS, provider="claude")
        claims = (self.claim("61 A.D.", "year", "source first year"),
                  self.claim("61 A.D. to 63 A.D.", label="source second interval"))
        row = found.orientation_rows[0]._replace(group=self.group(*claims), calendar_estimate=None)
        projected = found._replace(orientation_rows=(row,))
        rendered = wiring.render_annotations_tex(projected)
        self.assertIn("Proposals span A.D.~61--63", rendered)
        self.assertIn(wiring._tex_claim(claims[1]._replace(display_label=""), date_typography=True), rendered)
        for claim in claims:
            self.assertIn(claim.label, rendered)
        self.assertEqual(projected.orientation_rows[0].group.claims, claims)

    def test_relative_alternative_stays_in_evidence_beside_a_numerical_overview(self):
        claims = (self.claim("38 A.D. to 40 A.D."), self.claim("60 A.D. to 70 A.D."),
                  self.claim("after the earlier work", "relative"))
        self.assertEqual(self.display(*claims), "Proposals span A.D. 38–70")
        groups = wiring._orientation_estimates(self.group(*claims))
        self.assertEqual(tuple(claim for _, members in groups for claim in members), claims)

    def test_a_relative_alternative_cannot_drop_a_different_era(self):
        claims = (self.claim("40 A.D.", "year"), self.claim("50 A.D.", "year"),
                  self.claim("40 A.M.", "year"), self.claim("after the earlier work", "relative"))
        groups = wiring._orientation_estimates(self.group(*claims))
        self.assertEqual(len(groups), 2)
        self.assertEqual(set(claim for _, members in groups for claim in members), set(claims))
        self.assertIn("A.M. 40", self.display(*claims))

    def test_calendar_orientation_preserves_its_own_qualification_and_original_evidence(self):
        _, found, _ = page.projection(ALL_SAINTS, provider="claude")
        claim = self.claim("after the deportation", "relative")
        date = corpus.Date("interval", corpus.Endpoint(598, "bc", None, None, None),
                           corpus.Endpoint(597, "bc", None, None, None), None,
                           "After the deportation of c. 598–597 B.C.", None)
        estimate = corpus.OrientationCalendarEstimate(
            claim.subject, claim.relation, claim.profile, date, "same year possible",
            ("source.calendar-orientation",), "Fixture source basis", ("event.deportation",),
            "anchor-context", "event.deportation")
        row = found.orientation_rows[0]._replace(group=self.group(claim), calendar_estimate=estimate)
        projected = found._replace(orientation_rows=(row,))
        compact = wiring.orientation_date(row, compact=True)
        self.assertEqual(compact, "After the deportation of c. 598–597 B.C. (same year possible)")
        self.assertIn("After the deportation", wiring.orientation_date(row))
        self.assertNotIn("598", wiring.orientation_date(row))
        rendered = wiring.render_annotations_tex(projected)
        self.assertIn(wiring._date_tex(compact), rendered)
        self.assertIn(wiring._tex_claim(claim._replace(display_label=""), date_typography=True), rendered)
        evidence = page.render(projected, document=ALL_SAINTS, variant=page.EVIDENCE)
        self.assertIn("after the deportation", evidence.casefold())
        self.assertIn("source.calendar-orientation", evidence)
        self.assertIn("same year possible", evidence)
        self.assertEqual(wiring.annotation_payload(projected)["orientation_rows"][0]
                         ["calendar_estimate"]["anchor"], "event.deportation")


ADVENT_IV_B = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
               "propers/temporal/pc-s04-fourth-sunday-of-advent-year-b")
IMMACULATE_CONCEPTION = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                         "propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc")
# A published orientation-v3 leaf whose Introit shares one numbering note and
# whose evidence cites the straight-quoted locus "article 'David, King,'".
ADVENT_I_1962 = "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"
CORBETT_DAVID = "passage.catholic-encyclopedia.volume-4.new-york-1908.corbett-david-usual-chronology"
# A straight quote that opens a span. TeX sets it as a closing mark, so the
# reader form must print none (a source's own ``quoted words'' are elided).
STRAIGHT_QUOTE_OPENER = re.compile(r"(?<![\w'’`])'(?=[^\s'])")
# Production vocabulary a cold reader reported on the 2026-12-07 page: digitized
# delivery states, the corpus's own names for itself and its profiles, audit
# states, internal dotted addresses, and ASCII hyphens in number ranges.
PRODUCTION_VOCABULARY = re.compile(
    r"transcription|Gutenberg|eBook|eBible|latVUC|web state|online presentation"
    r"|web presentation|web delivery|as delivered|full-text presentation|USCCB|NABRE"
    r"|\bcorpus\b|research pending|Catholic critical|HTML|source-internal"
    r"|\b[0-9]?[A-Z][A-Za-z]*\.[0-9]+\.[0-9]|(?<=[0-9])-(?=[0-9])")
# Sealed macros: name, argument count, the visible argument (None: invisible).
SEALED = (("chronologyannotationreach", 3, None), ("chronologyannotationclaim", 6, 5),
          ("chronologyannotationgroup", 3, 2), ("chronologyannotationcomparisonclaim", 8, 7),
          ("chronologyannotationcomparisongroup", 4, 3), ("chronologyannotationanchorclaim", 9, 8),
          ("chronologyannotationanchorgroup", 8, 7))


def visible_text(tex: str) -> str:
    """What a reader sees of generated TeX: no comments, no sealed audit arguments,
    and a source's own quoted words (which may spell a range "80-90") elided."""
    tex = "\n".join(line for line in tex.splitlines()
                    if not line.lstrip().startswith("%") and not line.startswith("\\newcommand"))
    out, index = [], 0
    while index < len(tex):
        for name, count, keep in SEALED:
            if tex.startswith("\\" + name + "{", index):
                index += len(name) + 1
                arguments = []
                for _ in range(count):
                    depth, start = 0, index
                    while True:
                        depth += {"{": 1, "}": -1}.get(tex[index], 0)
                        index += 1
                        if depth == 0:
                            break
                    arguments.append(tex[start + 1:index - 1])
                if keep is not None:
                    out.append(visible_text(arguments[keep]))
                break
        else:
            out.append(tex[index])
            index += 1
    return re.sub(r"``.*?''", "``''", "".join(out), flags=re.S)


def as_presentation(document: str, provider: str, presentation: str):
    found = page.projection(document, provider=provider)[0]
    held = found._replace(presentation=presentation)
    return wiring.annotations(held, presentation=presentation)


class ReaderFormV4Tests(unittest.TestCase):
    """orientation-v4: v3's rows in reader form, gated to the leaves that declare it."""

    @classmethod
    def setUpClass(cls):
        cls.v3 = as_presentation(ADVENT_IV_B, "claude", wiring.ORIENTATION_V3)
        cls.v4 = as_presentation(ADVENT_IV_B, "claude", wiring.ORIENTATION_V4)
        cls.section = page.render(cls.v4, document=ADVENT_IV_B, variant=page.SECTION)
        cls.annotations = wiring.render_annotations_tex(cls.v4)
        cls.rows = visible_text(cls.annotations[cls.annotations.index("% presentation:"):])

    def test_the_declared_leaf_is_projected_as_v4(self):
        self.assertEqual(page.projection(ADVENT_IV_B, provider="claude")[1].presentation,
                         wiring.ORIENTATION_V4)
        self.assertEqual(wiring.ORIENTATION_PRESENTATION, wiring.ORIENTATION_V4)

    def test_range_in_a_passage_label_changes_only_on_display(self):
        row = self.v3.orientation_rows[0]
        label = "Antífona de los ramos y Sal 23 (24), 1-10"
        passage = row.passages[0]._replace(name=label)
        source = row._replace(passages=(passage,), passage_display=label + ": Ps. 23:1–10")
        reader = wiring._reader_row(source)
        self.assertEqual(wiring.orientation_passage(reader),
                         "Antífona de los ramos y Sal 23 (24), 1–10: Ps. 23:1–10")
        self.assertEqual(reader.passages, source.passages)
        self.assertEqual(reader.key, source.key)
        self.assertEqual(wiring.orientation_passage(source), label + ": Ps. 23:1–10")

    def test_a_whole_word_douay_book_name_takes_no_period(self):
        # 2 Samuel is the Douay "2 Kings": in a 1962 table "Kings" is a word of
        # the book's own title and takes no period.
        samuel = wiring.Citation("2 Samuel 7:1-5", "2 Samuel", "vulgate", (((7, 1, ""), (7, 5, "")),))
        self.assertEqual(wiring._passage_display_v4("First Reading", (samuel,), "roman-1962"),
                         "First Reading: 2 Kings 7:1\N{EN DASH}5")
        self.assertNotIn("Kings.", self.rows + self.section)
        # True abbreviations keep their period.
        self.assertIn("Is. 7:14b", self.rows)
        self.assertIn("Rom. 16:25--27", self.rows)
        self.assertEqual(wiring.reader_book_names()["2 Samuel"], "2 Kings")
        self.assertEqual(wiring.reader_book_names()["Isaiah"], "Is.")

    def test_a_book_cited_by_an_alias_takes_the_tables_abbreviation(self):
        # 2026-12-10: the Immaculate Conception's inputs cite "Isa" and "Lk",
        # aliases the citation parser accepts; v4 printed them beside "Gen.".
        def cite(ref, book, chapter, first, last):
            return wiring.Citation(ref, book, "", (((chapter, first, ""), (chapter, last, "")),))
        antiphon = cite("Isa 61:10", "Isaiah", 61, 10, 10)
        self.assertEqual(wiring._passage_display_v4("Entrance Antiphon", (antiphon,)),
                         "Entrance Antiphon: Is. 61:10")
        self.assertEqual(wiring._passage_display_v4("Gospel", (cite("Lk 1:26-38", "Luke", 1, 26, 38),)),
                         "Gospel: Luke 1:26\N{EN DASH}38")
        self.assertEqual(wiring._passage_display_v4("Gospel Acclamation", (cite("Cf. Lk 1:28", "Luke", 1, 28, 28),)),
                         "Gospel Acclamation: Cf. Luke 1:28")
        # Only a spelling the parser resolves to the citation's own book is respelled.
        self.assertEqual(wiring._passage_display_v4("Verse", (cite("See Lk 1:28", "Luke", 1, 28, 28),)),
                         "Verse: See Lk 1:28")
        # v3 keeps the alias: its published leaves regenerate their own bytes.
        self.assertEqual(wiring._passage_display_v3("Entrance Antiphon", (antiphon,)),
                         "Entrance Antiphon: Isa 61:10")
        found = as_presentation(IMMACULATE_CONCEPTION, "claude", wiring.ORIENTATION_V4)
        cells = [wiring.orientation_passage(row) for row in found.orientation_rows if row.passage_start]
        for cell in ("Entrance Antiphon: Is. 61:10", "Gospel: Luke 1:26\N{EN DASH}38",
                     "Gospel Acclamation: Cf. Luke 1:28"):
            self.assertIn(cell, cells)
        self.assertFalse([cell for cell in cells if re.search(r"\b(?:Isa|Lk)\b", cell)])

    def test_consecutive_citations_carry_one_numbering_note_once(self):
        # v2 printed a shared note once, after the last citation; v3 dropped
        # that without a recorded decision and v4 restores it.
        def psalm(ref, chapter, *spans):
            return wiring.Citation(ref, "Psalms", "hebrew", tuple(
                ((chapter, first, first_part), (chapter, last, last_part))
                for first, first_part, last, last_part in spans))
        strophes = psalm("Psalm 98:1, 2-3ab", 98, (1, "", 1, ""), (2, "", 3, "ab"))
        response = psalm("Psalm 98:1", 98, (1, "", 1, ""))
        other = psalm("Psalm 99:1", 99, (1, "", 1, ""))
        self.assertEqual(wiring._passage_display_v4("Responsorial Psalm", (strophes, response)),
                         "Responsorial Psalm: Ps. 98:1, 2\N{EN DASH}3ab, Ps. 98:1 (Heb.; Vg. 97)")
        # Distinct notes each stay beside their own citation.
        self.assertEqual(wiring._passage_display_v4("Psalm", (response, other, strophes)),
                         "Psalm: Ps. 98:1 (Heb.; Vg. 97), Ps. 99:1 (Heb.; Vg. 98), "
                         "Ps. 98:1, 2\N{EN DASH}3ab (Heb.; Vg. 97)")
        self.assertEqual(wiring._passage_display_v3("Responsorial Psalm", (strophes, response)),
                         "Responsorial Psalm: Ps. 98:1, 2\N{EN DASH}3ab (Heb.; Vg. 97), Ps. 98:1 (Heb.; Vg. 97)")
        cells = [wiring.orientation_passage(row) for row in self.v4.orientation_rows if row.passage_start]
        self.assertIn("Responsorial Psalm: Ps. 89:2\N{EN DASH}3, 4\N{EN DASH}5, 27, 29, Ps. 89:2a (Heb.; Vg. 88)",
                      cells)
        found = as_presentation(IMMACULATE_CONCEPTION, "claude", wiring.ORIENTATION_V4)
        self.assertIn("Responsorial Psalm: Ps. 98:1, 2\N{EN DASH}3ab, 3cd\N{EN DASH}4, Ps. 98:1 (Heb.; Vg. 97)",
                      [wiring.orientation_passage(row) for row in found.orientation_rows if row.passage_start])

    def test_a_quoted_locus_takes_typographic_marks_and_apostrophes_stay(self):
        # TeX sets a straight ' as a closing mark at both ends: the record's
        # "article 'David, King,'" printed ’David, King,’. The record keeps its
        # ASCII, because its fingerprint is bound; only the reader form changes.
        self.assertIn("article 'David, King,' printed p. 642", page.source_label(CORBETT_DAVID))
        self.assertIn("article \N{LEFT SINGLE QUOTATION MARK}David, King,\N{RIGHT SINGLE QUOTATION MARK} printed p. 642",
                      page.source_label(CORBETT_DAVID, reader=True))
        self.assertEqual(page.reader_source_text("A. J. Maas, 'Jesus Christ,' 'First Journey'"),
                         "A. J. Maas, ‘Jesus Christ,’ ‘First Journey’")
        # An apostrophe within or after a word opens nothing, inside a span or out.
        self.assertEqual(page.reader_source_text("David's reign; the Apostles' Creed"),
                         "David's reign; the Apostles' Creed")
        self.assertEqual(page.reader_source_text("article 'David's Psalms,' p. 4"), "article ‘David's Psalms,’ p. 4")
        self.assertEqual(page.reader_source_text("simoniam ('l)."), "simoniam ('l).")
        # A URL is printed as written. (A TeX command cannot reach this point:
        # the reader form reads plain library text, which `tex_escape` escapes after.)
        self.assertEqual(page.reader_source_text("https://example.org/?q='a'b and 'c'"),
                         "https://example.org/?q='a'b and ‘c’")
        section = page.render(as_presentation(IMMACULATE_CONCEPTION, "claude", wiring.ORIENTATION_V4),
                              document=IMMACULATE_CONCEPTION, variant=page.SECTION)
        self.assertIn("article ‘David, King,’ printed p. 642", section)
        self.assertNotIn("'David, King,'", section)

    def test_a_published_v3_leaf_keeps_its_own_bytes(self):
        # 2026-12-10's three corrections amend v4 only.
        found, projected, _why = page.projection(ADVENT_I_1962, provider="claude")
        self.assertEqual(projected.presentation, wiring.ORIENTATION_V3)
        cells = [wiring.orientation_passage(row) for row in projected.orientation_rows if row.passage_start]
        self.assertIn("Introit: Ps. 24:1\N{EN DASH}3 (Vg.; Heb. 25), Ps. 24:4 (Vg.; Heb. 25)", cells)
        section = page.render(projected, document=ADVENT_I_1962, variant=page.SECTION)
        self.assertIn("article 'David, King,' printed p. 642", section)
        v3 = as_presentation(IMMACULATE_CONCEPTION, "claude", wiring.ORIENTATION_V3)
        cells = [wiring.orientation_passage(row) for row in v3.orientation_rows if row.passage_start]
        self.assertIn("Entrance Antiphon: Isa 61:10", cells)
        self.assertIn("Responsorial Psalm: Ps. 98:1, 2\N{EN DASH}3ab, 3cd\N{EN DASH}4 (Heb.; Vg. 97), "
                      "Ps. 98:1 (Heb.; Vg. 97)", cells)

    def test_a_postconciliar_citation_is_not_renamed_into_another_book(self):
        # The Lectionary's reader knows "2 Kings" as another book: the
        # postconciliar Passage cell keeps the appointment's own 2 Samuel.
        cells = [wiring.orientation_passage(row) for row in self.v4.orientation_rows if row.passage_start]
        self.assertIn("First Reading: 2 Samuel 7:1\N{EN DASH}5, 8b\N{EN DASH}12, 14a, 16", cells)
        self.assertIn(r"\textit{First Reading: 2 Samuel 7:1--5, 8b--12, 14a, 16}", self.section)
        self.assertNotIn("First Reading: 2 Kings", self.rows + self.section)
        # A Douay name that names no other book is not a misreading, and the
        # Douay-Rheims edition's own loci keep its names.
        kings = wiring.Citation("1 Kings 19:4-8", "1 Kings", "vulgate", (((19, 4, ""), (19, 8, "")),))
        self.assertEqual(wiring._passage_display_v4("First Reading", (kings,), "postconciliar"),
                         "First Reading: 3 Kings 19:4\N{EN DASH}8")
        self.assertIn("The Holy Bible, Douay-Rheims (Challoner revision): 2 Kings 5:4", self.section)

    def test_no_production_vocabulary_reaches_the_reader(self):
        for name, text in (("rows", self.rows), ("section", visible_text(self.section))):
            self.assertIsNone(PRODUCTION_VOCABULARY.search(text), name)

    def test_substance_survives_the_reader_form(self):
        # The date, its authority, the alternatives and the second-hand report.
        for kept in ("A.M.~3416 (Haydock reporting Ussher)", "B.C.~586 (Reid and Meistermann)",
                     "B.C.~587 (Schets)", "B.C.~588 (Petavius as reported by Sloet)",
                     "Isaiah 40--55 in the introduction to the New American Bible, Revised Edition",
                     "modern Catholic scholarship"):
            self.assertIn(kept, self.section)
        self.assertIn("(period given by the New American Bible, Revised Edition; "
                      "prophecy precedes the return)", self.rows)
        self.assertIn("The Holy Bible, Douay-Rheims (Challoner revision): 2 Kings 5:4", self.section)
        self.assertIn("New American Bible, Revised Edition, United States Conference of Catholic "
                      "Bishops website (2026), Psalms introduction", self.section)
        # The source's raw label is sealed unchanged beside the reader display.
        self.assertIn("{alternate}{B.C. 588}{B.C.~588 (Petavius as reported by Sloet)}", self.annotations)

    def test_evidence_locators_are_in_reader_form(self):
        self.assertIn("Memorial Edition, Ps. 70:1);", self.section)
        self.assertIn("Memorial Edition, Ps. 88:1--51;", self.section)
        self.assertEqual(page.reader_locus("1K.21.1-15"), "1 Kings 21:1\N{EN DASH}15")
        self.assertEqual(page.reader_locus("responsa-i-ix"), "responsa I\N{EN DASH}IX")
        self.assertEqual(page.reader_locus("Psalms introduction"), "Psalms introduction")

    def test_a_quoted_title_opens_and_closes(self):
        # A record's straight-quoted article title printed in TeX as two
        # closing quotes (’David, King,’); v4 gives it its opening mark.
        self.assertEqual(page.reader_locus("article 'David, King,' printed p. 642, opening paragraph"),
                         "article \N{LEFT SINGLE QUOTATION MARK}David, King,\N{RIGHT SINGLE QUOTATION MARK}"
                         " printed p. 642, opening paragraph")
        for kept in ("Paul's Roman imprisonment", "the writers' dating", "Jesus' birth"):
            self.assertEqual(page.reader_source_text(kept), kept)
        document = "liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent"
        found, projected, _why = page.projection(document, provider="claude")
        self.assertEqual(projected.presentation, wiring.ORIENTATION_V4)
        section = page.render(projected, document=document, variant=page.SECTION)
        self.assertIn("article \N{LEFT SINGLE QUOTATION MARK}David, King,\N{RIGHT SINGLE QUOTATION MARK}", section)
        self.assertNotIn("'David", section)
        v3 = page.render(as_presentation(document, "claude", wiring.ORIENTATION_V3),
                         document=document, variant=page.SECTION)
        self.assertIn("article 'David, King,'", v3)

    def test_v4_changes_wording_only(self):
        # Same rows, keys, order, claims, sources and raw labels as v3.
        self.assertEqual([row.key for row in self.v3.orientation_rows],
                         [row.key for row in self.v4.orientation_rows])
        for old, new in zip(self.v3.orientation_rows, self.v4.orientation_rows):
            self.assertEqual([(claim.subject, claim.label, claim.sources, claim.disposition)
                              for claim in old.group.claims],
                             [(claim.subject, claim.label, claim.sources, claim.disposition)
                              for claim in new.group.claims])

    def test_v3_is_unchanged_for_the_leaves_that_keep_it(self):
        # Published v3 leaves regenerate their own bytes, defects included; the
        # freshness gates hold every one of them byte for byte.
        v3_section = page.render(self.v3, document=ADVENT_IV_B, variant=page.SECTION)
        self.assertIn(r"\textit{First Reading: 2 Kings. 7:1--5", v3_section)
        self.assertIn("Petavius via Sloet; transcription only", v3_section)
        self.assertIn("Project Gutenberg eBook 1581", v3_section)
        self.assertIn("Catholic critical chronology", v3_section)
        self.assertIn(page.EVIDENCE_INTRO, v3_section)
        self.assertIn("% Complete orientation-v3 table;", wiring.render_orientation_table(self.v3))

    def test_every_current_leaf_prints_no_production_vocabulary(self):
        # Every proper leaf with a chronology record, rendered as v4: a corpus
        # or library string that needs a new reader form fails here first, and
        # so does a straight-quoted span TeX would print with two closing marks.
        leaves = sorted({(path.parts[1], "/".join(path.parts[2:-2]))
                         for provider in ("claude", "gemini", "gpt")
                         for path in (p.relative_to(ROOT) for p in
                                      (ROOT / "src" / provider / "liturgy").rglob("research/chronology.toml"))})
        self.assertGreater(len(leaves), 50)
        for provider, document in leaves:
            found, projected, why = page.projection(document, provider=provider)
            if found is None or page.absent_reason(projected, why):
                continue
            projected = as_presentation(document, provider, wiring.ORIENTATION_V4)
            tex = wiring.render_annotations_tex(projected)
            text = (visible_text(tex[tex.index("% presentation:"):])
                    + visible_text(page.render(projected, document=document, variant=page.SECTION)))
            match = PRODUCTION_VOCABULARY.search(text)
            quote = STRAIGHT_QUOTE_OPENER.search(text)
            with self.subTest(provider=provider, document=document):
                self.assertIsNone(match, match and text[max(0, match.start() - 80):match.end() + 40])
                self.assertIsNone(quote, quote and text[max(0, quote.start() - 80):quote.end() + 40])


if __name__ == "__main__":
    unittest.main()
