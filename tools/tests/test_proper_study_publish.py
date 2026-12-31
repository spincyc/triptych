"""`convert`, `publish`, the web receipt and the split between content and publication checks."""
from __future__ import annotations

import fcntl
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _proper_publish as publish
import _proper_study as study

SCRATCH = ROOT / ".scratch/authoring-pipeline"
TEMPORAL = "liturgy/roman-rite/1962/propers/temporal/"
EN = "liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/"
ES = "liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/"
NATIVITY = TEMPORAL + "06-nativity-of-the-lord"
TLM, NOVUS = "library/traditional-latin-mass.md", "library/novus-ordo-liturgy.md"
RUN = "0123456789abcdef"
STAMPS = ("**Last revised (UTC):** 2026-12-30T23:08:26Z",
          "**Last revised (UTC):** 2026-12-30T23:08:26Z (uncommitted sources)",
          "**Última revisión · Last revised (UTC):** 2026-12-27T11:54:21Z",
          "**Última revisión · Last revised (UTC):** 2026-12-27T11:54:21Z (uncommitted sources)")


def page(words: str, stamp: str = STAMPS[0]) -> str:
    return f"# A page\n\n{words}\n\n{stamp}\n\nRights.\n"


class Root(unittest.TestCase):
    """A repository of the real catalogs, release register and registries, free to change."""

    def setUp(self):
        SCRATCH.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in (TLM, NOVUS, "es/" + TLM, "es/" + NOVUS, "release/public-alpha.json",
                     "release/site-languages.toml", "guidance/liturgy/postconciliar-propers-registry.md",
                     "guidance/liturgy/propers-production-plan.md"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / name, self.root / name)
        shutil.copytree(ROOT / "src/common/document-schemas", self.root / "src/common/document-schemas")

    def read(self, name: str) -> str:
        return (self.root / name).read_text(encoding="utf-8")

    def change(self, name: str, old: str, new: str) -> None:
        text = self.read(name)
        self.assertEqual(text.count(old), 1, (name, old[:120]))
        (self.root / name).write_text(text.replace(old, new), encoding="utf-8")


class PageDigest(Root):
    def digest(self, text: str) -> str:
        path = self.root / "page.md"
        path.write_text(text, encoding="utf-8")
        return publish.page_digest(path)

    def test_every_form_of_the_stamp_is_left_out_and_nothing_else(self):
        self.assertEqual({self.digest(page("Words.", stamp)) for stamp in STAMPS}, {self.digest(page("Words."))})
        self.assertEqual(self.digest(page("Words.")),
                         hashlib.sha256(b"# A page\n\nWords.\n\n\n\nRights.\n").hexdigest())
        self.assertNotEqual(self.digest(page("Words.")), self.digest(page("Words, changed.")))

    def test_the_stamp_is_the_one_the_converter_writes(self):
        import _edition_revision

        self.assertTrue(STAMPS[1].endswith(f"({_edition_revision.UNCOMMITTED})"))
        label = re.search(r"TriptychRevisedLabel@es-US.*?\{(.+?)\}", (ROOT / "src/common/preamble.tex").read_text())
        self.assertIn("Last revised (UTC)", label[1])

    def test_a_page_without_exactly_one_stamp_is_refused(self):
        for text in (page("Words.", ""), page(STAMPS[0]), page("Words.", STAMPS[0] + " and more")):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "one revision stamp"):
                self.digest(text)

    def test_the_stamp_that_restores_a_recorded_digest_is_found(self):
        reviewed = page("Words.", STAMPS[0].replace("30T23:08:26Z", "28T16:23:53Z"))
        recorded = hashlib.sha256(reviewed.encode()).hexdigest()
        self.assertEqual(publish.reviewed_stamp(page("Words."), recorded), "2026-12-28T16:23:53Z")


class Catalogs(Root):
    def plan(self, provider: str, document: str, catalog: str) -> dict[str, str]:
        return {path.relative_to(self.root).as_posix(): text for path, text in
                publish.planned_catalogs(self.root, provider, document, catalog).items()}

    def enter(self, provider: str, document: str, catalog: str) -> None:
        for name, text in self.plan(provider, document, catalog).items():
            (self.root / name).write_text(text, encoding="utf-8")

    def links(self, up: str, provider: str, document: str, labels) -> str:
        return " · ".join(f"[{label}]({up}web/{provider}/{document}{suffix}.html)"
                          for label, suffix in zip(labels, study.EDITIONS.values()))

    def english(self, provider: str, document: str) -> str:
        return self.links("../", provider, document, ("Study", "Synthesis", "Homily"))

    def assert_restores(self, provider: str, document: str, catalog: str, removals) -> None:
        """Take a published guide out by hand; the plan puts back the same bytes."""
        names = (catalog, "es/" + catalog.removeprefix("es/"))
        original = {name: self.read(name) for name in names}
        self.assertEqual(self.plan(provider, document, catalog), {})
        for name, old, new in removals:
            self.change(name, old, new)
        self.enter(provider, document, catalog)
        self.assertEqual({name: self.read(name) for name in names}, original)
        self.assertEqual(self.plan(provider, document, catalog), {})

    def test_a_1962_guide_is_entered_in_both_languages(self):
        spanish = f"Previsto · [en inglés](../../web/claude/{NATIVITY}.html)"
        self.assert_restores("claude", NATIVITY, TLM, (
            (TLM, self.english("claude", NATIVITY), "Planned"),
            (TLM, f"<!-- triptych-publication-id: claude:{NATIVITY} -->\n", ""),
            ("es/" + TLM, spanish, "Previsto")))

    def test_a_postconciliar_guide_of_one_cycle_is_entered(self):
        document = EN + "pc-s06-holy-family-of-jesus-mary-and-joseph-year-b"
        self.assert_restores("claude", document, NOVUS, (
            (NOVUS, "Year B: " + self.english("claude", document), "Planned"),
            (NOVUS, f"<!-- triptych-publication-id: claude:{document} -->\n", "")))

    def test_one_form_among_the_masses_of_a_feast_is_entered_in_order(self):
        document = EN + "pc-s05-nativity-of-the-lord-abc-night"
        self.assert_restores("gpt", document, NOVUS, (
            (NOVUS, "<br>Night · " + self.english("gpt", document), ""),
            (NOVUS, f"<!-- triptych-publication-id: {document} -->\n", "")))

    def test_another_cycle_keeps_its_place_and_its_bytes(self):
        base = EN + "pc-s44-eighteenth-sunday-in-ordinary-time-year-"
        self.change(NOVUS, "Year B: " + self.links("../", "gpt", base + "b", ("Study", "Synthesis")) + "<br>", "")
        self.enter("gpt", base + "b", NOVUS)
        line = next(line for line in self.read(NOVUS).splitlines() if base + "b.html" in line)
        cell = next(cell for cell in line.split("|") if base + "b.html" in cell)
        self.assertEqual([part.strip()[:8] for part in cell.split("<br>")], ["Year A: ", "Year B: ", "Year C: "])
        self.assertIn(self.english("gpt", base + "b"), cell)

    def test_a_spanish_guide_replaces_the_pointer_to_the_english_one(self):
        document = ES + "pc-s11-first-sunday-of-lent-year-b"
        english = EN + "pc-s11-first-sunday-of-lent-year-b"
        own = self.links("../../", "gpt", document, ("Estudio", "Síntesis", "Homilía"))
        self.assert_restores("gpt", document, "es/" + NOVUS, (
            ("es/" + NOVUS, own, f"Previsto · [en inglés](../../web/gpt/{english}.html)"),
            ("es/" + NOVUS, f"<!-- triptych-publication-id: {document} -->\n", "")))

    def test_a_row_that_names_no_guide_is_found_by_the_registry_and_its_place(self):
        document = EN + "pc-s56-thirtieth-sunday-in-ordinary-time-year-b"
        self.assertNotIn("pc-s56-", self.read(NOVUS))
        planned = self.plan("claude", document, NOVUS)
        self.assertEqual(set(planned), {NOVUS, "es/" + NOVUS})
        row = next(line for line in planned[NOVUS].splitlines() if "| " in line and document in line)
        self.assertTrue(row.startswith("| **Thirtieth Sunday in Ordinary Time** | Planned | Year B: [Study]"), row[:120])
        row = next(line for line in planned["es/" + NOVUS].splitlines() if document in line)
        self.assertIn("Trigésimo", row)
        self.assertIn("Año B: Previsto · [en inglés](", row)

    def test_every_other_entry_keeps_its_bytes(self):
        document = TEMPORAL + "21-first-sunday-of-lent"
        planned = self.plan("claude", document, TLM)
        self.assertEqual(set(planned), {TLM, "es/" + TLM})
        for name, text in planned.items():
            new = [line for line in text.split("\n") if line != f"<!-- triptych-publication-id: claude:{document} -->"]
            changed = [(old, line) for old, line in zip(self.read(name).split("\n"), new, strict=True) if old != line]
            self.assertEqual(len(changed), 1)
            cells = [(old, cell) for old, cell in zip(*(line.split("|") for line in changed[0]), strict=True)
                     if old != cell]
            self.assertEqual([old for old, _ in cells], [" Previsto " if name.startswith("es/") else " Planned "])

    def test_an_uncertain_row_or_cell_is_refused_with_its_reason(self):
        lent = TEMPORAL + "21-first-sunday-of-lent"
        line = next(line for line in self.read(TLM).splitlines() if line.startswith("| 21 |"))
        cases = (
            (line, line + "\n" + line, "2 rows for id 21"),
            (line, line.replace("| 21 |", "| 121 |"), "no rows for id 21"),
            (line, line.replace("| Planned |", "| Planned, see the handbook |"), "something other than this guide"),
            (line, line.replace("| Planned |", f"| [Study](../web/claude/{NATIVITY}.html) |"), "links another Mass"))
        original = self.read(TLM)
        for old, new, reason in cases:
            with self.subTest(reason=reason):
                self.assertNotEqual(old, new)
                self.change(TLM, old, new)
                with self.assertRaisesRegex(ValueError, reason):
                    self.plan("claude", lent, TLM)
                (self.root / TLM).write_text(original, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "names no lectionary cycle"):
            self.plan("claude", EN + "pc-s56-thirtieth-sunday-in-ordinary-time", NOVUS)
        with self.assertRaisesRegex(ValueError, "Mass form 'noon'"):
            self.plan("claude", EN + "pc-s05-nativity-of-the-lord-abc-noon", NOVUS)
        marker = f"<!-- triptych-publication-id: claude:{NATIVITY} -->\n"
        self.change(TLM, marker, marker * 2)
        with self.assertRaisesRegex(ValueError, "more than once"):
            self.plan("claude", NATIVITY, TLM)


class Publish(Root):
    """A real leaf's records, with the converter replaced by pages the test writes."""

    def setUp(self):
        super().setUp()
        self.document = NATIVITY
        self.leaf = self.root / "src/claude" / NATIVITY
        (self.leaf / "research").mkdir(parents=True)
        for name in ("publication.toml", "main.tex"):
            shutil.copy(ROOT / "src/claude" / NATIVITY / name, self.leaf / name)
        self.declare('eligibility = "eligible"')
        self.pages = {edition: page(f"The {edition} edition.") for edition in study.EDITIONS}
        links = " · ".join(f"[{label}](../web/claude/{NATIVITY}{suffix}.html)" for label, suffix in
                           zip(("Study", "Synthesis", "Homily"), study.EDITIONS.values()))
        self.change(TLM, links, "Planned")
        self.change(TLM, f"<!-- triptych-publication-id: claude:{NATIVITY} -->\n", "")
        self.write_run()
        for target, replacement in ((patch.object(study, "scope", return_value=TLM), None),
                                    (patch.object(study, "run"), None),
                                    (patch.object(publish, "convert_pages", side_effect=self.convert), None)):
            target.start()
            self.addCleanup(target.stop)

    def declare(self, eligibility: str) -> None:
        (self.leaf / "web-edition.toml").write_text(
            f'schema = 1\nrecord_type = "web-edition"\ndocument = "{NATIVITY}"\n\n{eligibility}\n'
            'blocking_constructs = []\nreviewed = "2026-12-24"\n', encoding="utf-8")

    def convert(self, root, provider, document, editions, out):
        made = {}
        for edition in editions:
            made[edition] = out / provider / f"{document}{study.EDITIONS[edition]}.md"
            made[edition].parent.mkdir(parents=True, exist_ok=True)
            made[edition].write_text(self.pages[edition], encoding="utf-8")
        return made

    def write_run(self, *, by_reference: bool = True, disposition: str = "PASS") -> None:
        run = publish.run_directory(self.root, RUN)
        state = {"normalized_args": {"provider": "claude", "proper": NATIVITY}, "result_hashes": []}
        events = []
        for edition, stage in publish.REVIEWS.items():
            held = publish.run_page(self.root, RUN, "claude", NATIVITY, edition)
            held.parent.mkdir(parents=True, exist_ok=True)
            held.write_text(self.pages[edition], encoding="utf-8")
            seal = {"files": {}, "pages": {held.relative_to(self.root).as_posix(): publish.page_digest(held)}}
            if by_reference:
                body = json.dumps(seal, sort_keys=True, separators=(",", ":")).encode()
                stored = run / "seals" / f"{stage}-0001.json"
                stored.parent.mkdir(exist_ok=True)
                stored.write_bytes(body)
                seal = {"files": 0, "path": stored.relative_to(self.root).as_posix(),
                        "sha256": hashlib.sha256(body).hexdigest()}
            for iteration, verdict in ((0, "CHANGES_REQUIRED"), (1, disposition)):
                body = json.dumps({"stage": stage, "disposition": verdict, "review_inputs": seal}).encode()
                result = run / "results" / f"{stage}-{iteration:04d}.json"
                result.parent.mkdir(exist_ok=True)
                result.write_bytes(body)
                state["result_hashes"].append({
                    "stage": stage, "iteration": iteration, "disposition": verdict,
                    "path": result.relative_to(self.root).as_posix(), "hash": hashlib.sha256(body).hexdigest()})
                events.append({"event": "result", "stage": stage, "iteration": iteration,
                               "timestamp": f"2026-12-3{iteration}T01:02:03Z", "usage": {"model": "test-model"}})
        (run / "state.json").write_text(json.dumps(state))
        (run / "events.jsonl").write_text("".join(json.dumps(event) + "\n" for event in events))

    def publish(self) -> list[str]:
        return publish.publish(self.root, "claude", NATIVITY, RUN)

    def tree(self) -> dict[str, bytes]:
        return {path.relative_to(self.root).as_posix(): path.read_bytes()
                for name in ("library", "es", "release", "src") for path in (self.root / name).rglob("*")
                if path.is_file()}

    def assert_refused(self, reason: str) -> None:
        before = self.tree()
        with self.assertRaisesRegex(ValueError, reason):
            self.publish()
        self.assertEqual(before, self.tree())

    def test_publish_writes_every_record_once(self):
        shutil.rmtree(self.root / "release/publications", ignore_errors=True)
        changed = self.publish()
        releases = [f"release/publications/claude/{NATIVITY}{suffix}.json" for suffix in study.EDITIONS.values()]
        leaf = f"src/claude/{NATIVITY}"
        self.assertEqual(set(changed), {*releases, TLM, f"{leaf}/research/web-artifact.json", f"{leaf}/web-edition.toml"})
        self.assertEqual(self.read(TLM), (ROOT / TLM).read_text(encoding="utf-8"))
        for name in releases:
            self.assertEqual(self.read(name), (ROOT / name).read_text(encoding="utf-8"))
        receipt = json.loads(self.read(f"{leaf}/research/web-artifact.json"))
        self.assertEqual((receipt["schema"], receipt["provider"], receipt["document"]), (2, "claude", NATIVITY))
        self.assertEqual({role: output["id"] for role, output in receipt["outputs"].items()},
                         {"canonical": NATIVITY, "synthesis": NATIVITY + "-synthesis", "homily": NATIVITY + "-homily"})
        before = self.tree()
        self.assertEqual(self.publish(), [])
        self.assertEqual(before, self.tree())
        study.publication(self.root, "claude", NATIVITY, mode="source")

    def test_the_inspection_says_what_the_run_shows(self):
        self.write_run(by_reference=False)
        self.publish()
        text = self.read(f"src/claude/{NATIVITY}/web-edition.toml")
        record = tomllib.loads(text)
        self.assertEqual((record["eligibility"], record["reviewed"], record["inspected"]),
                         ("eligible", "2026-12-24", "2026-12-31"))
        results = publish.run_directory(self.root, RUN) / "results"
        for held, stage in ((record, "study-review"), (record["companions"]["synthesis"], "synthesis-review"),
                            (record["companions"]["homily"], "homily-review")):
            self.assertTrue(held["inspected_by"].startswith("test-model: "))
            self.assertIn(f"run {RUN}, independent {stage} iteration 1", held["inspected_by"])
            self.assertIn(hashlib.sha256((results / f"{stage}-0001.json").read_bytes()).hexdigest(), held["inspection"])
            self.assertIn("No browser view", held["inspection"])
        self.assertTrue(text.startswith('schema = 1\nrecord_type = "web-edition"\n'))

    def test_the_reviewer_is_the_model_the_run_recorded_and_no_other(self):
        # The guide's directory says who wrote it, not who reviewed it.
        events = publish.run_directory(self.root, RUN) / "events.jsonl"
        events.write_text("".join(json.dumps({key: value for key, value in json.loads(line).items()
                                              if key != "usage" or "study" not in line}) + "\n"
                                  for line in events.read_text().splitlines()))
        self.publish()
        record = tomllib.loads(self.read(f"src/claude/{NATIVITY}/web-edition.toml"))
        self.assertTrue(record["inspected_by"].startswith("reviewer model not recorded: "))
        self.assertTrue(record["companions"]["homily"]["inspected_by"].startswith("test-model: "))
        self.assertNotIn("Claude", str(record))

    def test_a_guide_entered_during_the_conversion_is_kept(self):
        other = TEMPORAL + "21-first-sunday-of-lent"

        def convert(*arguments):
            for path, text in publish.planned_catalogs(self.root, "claude", other, TLM).items():
                path.write_text(text, encoding="utf-8")
            return self.convert(*arguments)

        with patch.object(publish, "convert_pages", side_effect=convert):
            self.publish()
        for document in (other, NATIVITY):
            for text in (f"claude/{document}.html", f"<!-- triptych-publication-id: claude:{document} -->"):
                self.assertIn(text, self.read(TLM))
            self.assertIn(f"claude/{document}.html", self.read("es/" + TLM))

    def test_the_records_are_planned_and_written_under_a_lock(self):
        planned = []

        def plan(*arguments):
            with (self.root / publish.LOCK).open("a") as held:
                try:
                    fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    planned.append("free")
                except BlockingIOError:
                    planned.append("held")
            return real(*arguments)

        real = publish.planned_catalogs
        (self.root / publish.LOCK).parent.mkdir(parents=True, exist_ok=True)
        with patch.object(publish, "planned_catalogs", side_effect=plan):
            self.publish()
        self.assertEqual(planned[-1], "held")

    def test_it_never_records_a_page_no_reviewer_passed(self):
        self.pages["homily"] = page("The homily, changed since its review.")
        self.assert_refused("the homily page is not the one its reviewer read")

    def test_a_new_stamp_alone_changes_nothing(self):
        self.pages = {edition: text.replace(STAMPS[0], STAMPS[1]) for edition, text in self.pages.items()}
        self.publish()

    def test_a_run_that_did_not_accept_or_did_not_see_the_page_is_refused(self):
        self.write_run(disposition="CHANGES_REQUIRED")
        self.assert_refused("no accepted study-review")
        self.write_run()
        run = publish.run_directory(self.root, RUN)
        seal = run / "seals/synthesis-review-0001.json"
        seal.write_bytes(seal.read_bytes() + b" ")
        self.assert_refused("seal of synthesis-review is missing or altered")
        self.write_run()
        result = run / "results/study-review-0001.json"
        body = json.dumps({"disposition": "PASS", "review_inputs": {"files": {}}}).encode()
        result.write_bytes(body)
        self.assert_refused("study-review result is missing or altered")
        state = json.loads((run / "state.json").read_text())
        state["result_hashes"][1]["hash"] = hashlib.sha256(body).hexdigest()
        (run / "state.json").write_text(json.dumps(state))
        self.assert_refused("not sealed with the converted page")
        state["normalized_args"]["provider"] = "gpt"
        (run / "state.json").write_text(json.dumps(state))
        self.assert_refused("is for gpt/")

    def test_the_author_decides_eligibility_and_a_hold_stands(self):
        path = self.leaf / "web-edition.toml"
        text = path.read_text()
        path.unlink()
        self.assert_refused("web-edition.toml is missing")
        self.declare('eligibility = "ineligible"')
        self.assert_refused("'ineligible': no web reader")
        path.write_text(text)
        record = self.root / f"release/publications/claude/{NATIVITY}-homily.json"
        record.parent.mkdir(parents=True)
        record.write_text('{"status": "hold", "authorization": "perpetual-public-repository-2026"}\n')
        self.assert_refused("records status 'hold'")

    def test_an_uncertain_catalog_writes_nothing_and_exits_one(self):
        line = next(line for line in self.read(TLM).splitlines() if line.startswith("| 06 |"))
        self.change(TLM, line + "\n", "")
        self.assert_refused("no rows for id 06")
        errors = io.StringIO()
        arguments = ["_proper_study.py", "publish", "--root", str(self.root), "--provider", "claude",
                     "--document", NATIVITY, "--run-id", RUN]
        with patch.object(sys, "argv", arguments), redirect_stderr(errors), redirect_stdout(io.StringIO()):
            self.assertEqual(study.main(), 1)
        self.assertIn("no rows for id 06", errors.getvalue())

    def test_the_publication_check_reports_records_only(self):
        self.publish()
        with patch.object(study, "source_state", side_effect=AssertionError("content judged")), \
                patch.object(study, "manifest", side_effect=AssertionError("manifest read")):
            study.check(self.root, "claude", NATIVITY, "publication", None, mode="source")
        receipt = self.leaf / study.WEB_RECEIPT
        good = receipt.read_text()
        self.pages["synthesis"] = page("Changed.")
        with self.assertRaisesRegex(ValueError, r"current sources convert to \(synthesis\)"):
            study.publication(self.root, "claude", NATIVITY, mode="source")
        receipt.write_text(json.dumps({"schema": 1, "provider": "claude", "document": NATIVITY,
                                       "web": "build/web/x.md", "sha256": "0" * 64}))
        with self.assertRaisesRegex(ValueError, "renew-web-receipt --provider claude --document " + NATIVITY):
            study.publication(self.root, "claude", NATIVITY, mode="source")
        receipt.write_text(good)
        (self.root / f"release/publications/claude/{NATIVITY}-homily.json").unlink()
        with self.assertRaisesRegex(ValueError, "missing release record for homily"):
            study.publication(self.root, "claude", NATIVITY, mode="source")

    def test_a_schema_1_receipt_is_renewed_only_when_its_page_is_todays(self):
        receipt = self.leaf / study.WEB_RECEIPT
        reviewed = self.pages["research"].replace("T23:08:26Z", "T16:23:53Z")

        def record(text: str) -> None:
            receipt.write_text(json.dumps({"schema": 1, "provider": "claude", "document": NATIVITY,
                                           "web": "build/web/x.md",
                                           "sha256": hashlib.sha256(text.encode()).hexdigest()}))

        record(reviewed)
        self.assertIn("2026-12-30T16:23:53Z", publish.renew_receipt(self.root, "claude", NATIVITY))
        self.assertEqual(json.loads(receipt.read_text())["schema"], 2)
        self.assertIn("already", publish.renew_receipt(self.root, "claude", NATIVITY))
        record(reviewed.replace("The research", "Another"))
        before = receipt.read_text()
        with patch.object(publish, "reviewed_stamp", return_value=None), \
                self.assertRaisesRegex(ValueError, "needs a new review"):
            publish.renew_receipt(self.root, "claude", NATIVITY)
        self.assertEqual(before, receipt.read_text())


class NativityReceipt(unittest.TestCase):
    def test_the_committed_receipt_is_schema_2(self):
        receipt = json.loads((ROOT / "src/claude" / NATIVITY / study.WEB_RECEIPT).read_text())
        self.assertEqual(receipt, publish.receipt("claude", NATIVITY, {
            edition: receipt["outputs"][role]["sha256"] for edition, role in publish.ROLES.items()}))


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class ConvertOneEdition(unittest.TestCase):
    """The real converter on a small guide whose homily is absent, then half written."""

    def setUp(self):
        SCRATCH.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for directory in ("scripts", "src/common"):
            shutil.copytree(ROOT / directory, self.root / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("tools/web-edition", "tools/check-web-edition", "requirements-public-alpha.txt"):
            (self.root / name).parent.mkdir(exist_ok=True)
            shutil.copy2(ROOT / name, self.root / name)
        self.leaf = self.root / "src/gpt" / NATIVITY
        (self.leaf / "sections").mkdir(parents=True)
        (self.leaf / "proper-components.toml").write_text(
            'schema = 2\nformat_contract = "propers-format-v1"\nelement_keys = ["collect"]\n'
            'appointed_text_completeness = "complete"\n'
            'synthesis_entrypoint = "synthesis.tex"\nhomily_entrypoint = "homily.tex"\n'
            '[[components]]\nkey = "texts"\npath = "sections/texts.tex"\nmodes = ["research"]\n'
            '[[components]]\nkey = "concise"\npath = "sections/concise.tex"\nmodes = ["synthesis"]\n')
        for name, section in (("main", "texts"), ("synthesis", "concise")):
            (self.leaf / f"{name}.tex").write_text(
                "\\input{common/preamble}\n\\input{common/propers-format}\n"
                f"\\hypersetup{{pdftitle={{Study}},pdfsubject={{A small guide}}}}\n\\begin{{document}}\n"
                f"\\input{{{NATIVITY}/sections/{section}}}\n\\input{{{NATIVITY}/generation-metadata}}\n"
                "\\end{document}\n")
            (self.leaf / f"sections/{section}.tex").write_text(
                "\\section{Collect}\\label{proper-collect} Appointed prayer.\n")
        (self.leaf / "generation-metadata.tex").write_text(
            "\\AIModelContribution{test-model}{effort=high}{Test CLI 1.0}\n")
        (self.leaf / "web-edition.toml").write_text(
            f'schema = 1\nrecord_type = "web-edition"\ndocument = "{NATIVITY}"\n'
            'eligibility = "eligible"\nblocking_constructs = []\nreviewed = "2026-01-01"\n')
        publish.run_directory(self.root, RUN).mkdir(parents=True)
        # The revision stamp comes from Git; an empty history makes every source uncommitted.
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True, capture_output=True)

    def convert(self, edition: str) -> Path:
        with patch.object(publish, "__file__", str(self.root / "scripts/_proper_publish.py")):
            return publish.convert(self.root, "gpt", NATIVITY, edition, RUN)

    def test_the_concise_study_converts_while_the_homily_is_unwritten(self):
        made = self.convert("synthesis")
        self.assertEqual(made, publish.run_page(self.root, RUN, "gpt", NATIVITY, "synthesis"))
        whole = publish.page_digest(made)
        self.assertFalse(publish.run_page(self.root, RUN, "gpt", NATIVITY, "homily").exists())
        with self.assertRaisesRegex(ValueError, "has no homily.tex"):
            self.convert("homily")
        (self.leaf / "homily.tex").write_text("\\begin{document}\n\\input{" + NATIVITY + "/sections/miss")
        manifest = self.leaf / "proper-components.toml"
        manifest.write_text(manifest.read_text() + '[[components]]\nkey = "spoken"\npath = "sections/spoken.tex"\n'
                            'modes = ["homily"]\n')
        self.assertEqual(publish.page_digest(self.convert("synthesis")), whole)
        with self.assertRaises(ValueError):
            self.convert("homily")
        self.assertFalse(publish.run_page(self.root, RUN, "gpt", NATIVITY, "homily").exists())


if __name__ == "__main__":
    unittest.main()
