#!/usr/bin/env python3
"""proper-study v22: a publication language derived from the identity.

The engine derives an argument at seed and attaches fragments conditionally
on an argument's value. proper-study uses both to compile Spanish (es-US)
instructions for a Misal Romano identity, while an English run compiles the
fragments it compiled before. The document type and the Scriptural Date and
Location page read the same derivation for their fixed text. A research
handoff that carries a generated block must still match its counterpart.
"""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
import io
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import _document_types as document_types  # noqa: E402
import _proper_chronology as chronology  # noqa: E402
import _proper_chronology_page as chronology_page  # noqa: E402
import _proper_components as components  # noqa: E402
import _proper_handoff as handoff  # noqa: E402
import _proper_study as study  # noqa: E402
from _workflow import WorkflowEngine, WorkflowError, _validate_workflow  # noqa: E402
from test_workflow_adversarial import WORKFLOW, engine_for, make_repo  # noqa: E402

TEMPORAL_ES = ("liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/"
               "propers/temporal/")
TEMPORAL_EN = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
               "propers/temporal/")
ES_S01 = TEMPORAL_ES + "pc-s01-first-sunday-of-advent-year-b"
ES_S02 = TEMPORAL_ES + "pc-s02-second-sunday-of-advent-year-b"
EN_S01 = TEMPORAL_EN + "pc-s01-first-sunday-of-advent-year-b"
TLM = "liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost"
TLM_01 = "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"
ES_TLM_01 = "liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent"
HANDOFFS = "workflows/handoffs/spanish-advent-2026-12-12"
SPANISH_CHECKS = ("spanish-verb-forms", "english-leakage", "citation-format", "quotation-sources")

SCRATCH = ROOT / ".scratch/proper-study-language"
SCRATCH.mkdir(parents=True, exist_ok=True)

loader = importlib.machinery.SourceFileLoader("language_launcher", str(ROOT / "tools/tpt"))
spec = importlib.util.spec_from_loader(loader.name, loader)
launcher = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = launcher
spec.loader.exec_module(launcher)

# A derivation that needs no repository: the doc id's prefix is the language.
DERIVE = "case {doc} in es*) echo es-US;; *) echo en-US;; esac"


def language_workflow(**changes) -> dict:
    workflow = copy.deepcopy(WORKFLOW)
    workflow["argument_schema"]["lang"] = {
        "type": "string", "derived": DERIVE, "description": "derived language"}
    workflow["stages"][0]["fragments_when"] = [
        {"when": {"lang": "es-US"}, "fragments": ["synthetic/spanish.md"]}]
    for key, value in changes.items():
        workflow[key] = value
    return workflow


class EngineLanguageCase(unittest.TestCase):
    def repo(self, workflow: dict) -> Path:
        repo = make_repo(workflow, suffix="-language")
        self.addCleanup(shutil.rmtree, repo, ignore_errors=True)
        (repo / "workflows/fragments/synthetic/spanish.md").write_text(
            "INSTRUCCIONES EN ESPAÑOL for {doc}\n", encoding="utf-8")
        return repo

    def packet(self, engine: WorkflowEngine, doc: str) -> tuple[dict, str]:
        boot = engine.seed("adv-wf", {"doc": doc, "provider": "gpt"})
        return boot, Path(boot["packet_abs_path"]).read_text(encoding="utf-8")


class DerivedArgumentTests(EngineLanguageCase):
    def test_the_derived_value_is_an_argument_of_the_run(self):
        engine = engine_for(self.repo(language_workflow()))
        boot, text = self.packet(engine, "es1")
        self.assertIn('"lang":"es-US"', text)
        english, english_text = self.packet(engine, "en1")
        self.assertIn('"lang":"en-US"', english_text)
        self.assertNotEqual(boot["run_id"], english["run_id"])
        # Replay derives the same value and returns the same run.
        self.assertEqual(engine.seed("adv-wf", {"doc": "es1", "provider": "gpt"})["run_id"],
                         boot["run_id"])

    def test_a_derived_argument_cannot_be_supplied(self):
        engine = engine_for(self.repo(language_workflow()))
        with self.assertRaisesRegex(WorkflowError, "derived by the workflow"):
            engine.seed("adv-wf", {"doc": "es1", "provider": "gpt", "lang": "en-US"})

    def test_a_failing_or_malformed_derivation_fails_the_seed(self):
        for command in ("exit 3", "echo 'two words'", "true"):
            with self.subTest(command=command):
                workflow = language_workflow()
                workflow["argument_schema"]["lang"]["derived"] = command
                engine = engine_for(self.repo(workflow))
                with self.assertRaisesRegex(WorkflowError, "cannot derive argument 'lang'"):
                    engine.seed("adv-wf", {"doc": "es1", "provider": "gpt"})

    def test_a_derived_argument_is_neither_required_defaulted_nor_the_document(self):
        for change in ({"required": True}, {"default": "en-US"}, {"derived": ""}):
            with self.subTest(change=change):
                workflow = language_workflow()
                workflow["argument_schema"]["lang"].update(change)
                with self.assertRaisesRegex(WorkflowError, "derived argument"):
                    _validate_workflow(workflow, Path("adv-wf.json"))
        workflow = language_workflow()
        workflow["argument_schema"]["doc"]["derived"] = "echo x"
        workflow["argument_schema"]["doc"].pop("required")
        with self.assertRaisesRegex(WorkflowError, "derived argument"):
            _validate_workflow(workflow, Path("adv-wf.json"))


class ConditionalFragmentTests(EngineLanguageCase):
    def test_conditional_fragments_follow_the_stage_fragments_only_when_matched(self):
        engine = engine_for(self.repo(language_workflow()))
        _, spanish = self.packet(engine, "es1")
        _, english = self.packet(engine, "en1")
        self.assertIn("INSTRUCCIONES EN ESPAÑOL for es1", spanish)
        self.assertNotIn("INSTRUCCIONES", english)
        own = (engine.workflows_dir / "fragments/synthetic/work-a.md").read_text().strip()
        self.assertLess(spanish.index(own.splitlines()[0]), spanish.index("INSTRUCCIONES"))

    def test_the_digest_covers_conditional_fragments(self):
        """Even a run the condition does not match is bound to the fragment's bytes."""
        def digest(repo: Path) -> str:
            boot = engine_for(repo).seed("adv-wf", {"doc": "en1", "provider": "gpt"})
            return next(line for line in Path(boot["packet_abs_path"]).read_text().splitlines()
                        if line.startswith("WORKFLOW_DIGEST"))

        repo = self.repo(language_workflow())
        before = digest(repo)
        (repo / "workflows/fragments/synthetic/spanish.md").write_text("changed\n")
        shutil.rmtree(repo / "build", ignore_errors=True)
        self.assertNotEqual(before, digest(repo))

    def test_malformed_conditions_are_refused(self):
        for entries in ([], [{"when": {"undeclared": "x"}, "fragments": ["synthetic/spanish.md"]}],
                        [{"when": {"lang": "es-US"}, "fragments": []}],
                        [{"when": {"lang": 1}, "fragments": ["synthetic/spanish.md"]}],
                        [{"when": {"lang": "es-US"}, "fragments": ["a.md"], "extra": 1}]):
            with self.subTest(entries=entries):
                workflow = language_workflow()
                workflow["stages"][0]["fragments_when"] = entries
                with self.assertRaisesRegex(WorkflowError, "fragments_when"):
                    _validate_workflow(workflow, Path("adv-wf.json"))


class DefinitionTests(unittest.TestCase):
    def setUp(self):
        self.workflow = WorkflowEngine(ROOT, ROOT / "workflows").load_workflow("proper-study")
        self.stages = {stage["id"]: stage for stage in self.workflow["stages"]}

    def test_version_22_derives_language_and_never_takes_it(self):
        self.assertEqual(self.workflow["version"], 22)
        language = self.workflow["argument_schema"]["language"]
        self.assertEqual(language["derived"],
                         "python3 scripts/_proper_study.py language --document {proper}")
        scope = self.stages["scope-gate"]["checks"][0]["command"]
        self.assertIn("--language {language} --research-handoff {research_handoff}", scope)

    def test_spanish_fragments_exist_and_attach_only_for_es_us(self):
        attached = {}
        for sid, stage in self.stages.items():
            for entry in stage.get("fragments_when", []):
                self.assertEqual(entry["when"], {"language": "es-US"})
                for fragment in entry["fragments"]:
                    self.assertTrue((ROOT / "workflows/fragments" / fragment).is_file(), fragment)
                    self.assertNotIn(fragment, stage.get("fragments", []))
                attached[sid] = entry["fragments"]
        self.assertTrue(all("proper-study/contract-es.md" in fragments
                            for fragments in attached.values()))
        for sid in ("resolve-context", "research", "research-review", "author-study",
                    "study-review", "derive-synthesis", "synthesis-review", "derive-homily",
                    "homily-review", "web-review", "install-publication"):
            self.assertIn(sid, attached)
        for sid in ("study-review", "synthesis-review", "homily-review", "web-review",
                    "research-review"):
            self.assertIn("proper-study/review-es.md", attached[sid])

    def test_every_content_preflight_runs_the_spanish_screens(self):
        for sid, edition in (("study-preflight", "research"), ("synthesis-preflight", "synthesis"),
                             ("homily-preflight", "homily")):
            ids = [check["id"] for check in self.stages[sid]["checks"]]
            with self.subTest(stage=sid):
                for check in SPANISH_CHECKS:
                    self.assertIn(check, ids)
                    command = next(item["command"] for item in self.stages[sid]["checks"]
                                   if item["id"] == check)
                    self.assertIn(f"--edition {edition} --check {check}", command)
                self.assertEqual(ids.index("spanish-verb-forms"), ids.index("section-references") + 1)


class LanguageDerivationTests(unittest.TestCase):
    def test_the_language_table_decides_the_identity_language(self):
        self.assertEqual(study.language(ROOT, ES_S01), "es-US")
        self.assertEqual(study.language(ROOT, EN_S01), "en-US")
        self.assertEqual(study.language(ROOT, TLM), "en-US")

    def test_the_language_seal_is_absent_for_the_default_language(self):
        self.assertIsNone(study.language_seal(ROOT, EN_S01))
        seal = study.language_seal(ROOT, ES_S01)
        self.assertEqual(seal["tag"], "es-US")
        self.assertEqual(seal["decided"], {
            "prefix": "es/",
            "edition_locale": "misal-romano-tercera-edicion-es-us-2018",
            "counterpart": EN_S01,
        })

    def test_a_spanish_identity_routes_to_the_spanish_catalog(self):
        self.assertEqual(study.catalog_prefix(ROOT, ES_S01), "es/")
        self.assertEqual(study.catalog_prefix(ROOT, EN_S01), "")
        self.assertEqual(study.catalog_root_link("es/library/novus-ordo-liturgy.md"), "../../")
        self.assertEqual(study.catalog_root_link("library/novus-ordo-liturgy.md"), "../")

    def test_scope_refuses_a_run_whose_language_moved(self):
        with patch.object(study, "identity", return_value="es/library/novus-ordo-liturgy.md"), \
                self.assertRaisesRegex(ValueError, "seed a new run"):
            study.scope(ROOT, "claude", ES_S01, expected_language="en-US")

    def test_the_launcher_never_passes_language(self):
        engine = WorkflowEngine(ROOT, ROOT / "workflows")
        with self.assertRaisesRegex(launcher.ToolError, "derived by the workflow"):
            launcher._workflow_seed(engine, "proper-study", ES_S01,
                                    ["--provider", "claude", "--language", "es-US"])
        output = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with patch.object(engine, "seed_bytes", return_value=b"{}") as seed, \
                patch.object(sys, "stdout", output):
            launcher._workflow_seed(engine, "proper-study", ES_S01, ["--provider", "claude"])
        self.assertNotIn("language", seed.call_args.args[1])


class HandoffTests(unittest.TestCase):
    def test_the_tracked_dossiers_carry_current_generated_blocks(self):
        for key, document in (("pc-s01", ES_S01), ("pc-s02", ES_S02)):
            with self.subTest(dossier=key):
                path = f"{HANDOFFS}/{key}.md"
                study.research_handoff(ROOT, path, "claude", document)
                text = (ROOT / path).read_text(encoding="utf-8")
                self.assertIn("Everything in this dossier is a lead", text)
                self.assertIn(f"src/claude/{EN_S01 if key == 'pc-s01' else TEMPORAL_EN}", text)

    def test_a_stale_block_and_unreadable_paths_are_refused(self):
        with tempfile.TemporaryDirectory(dir=SCRATCH) as directory:
            stale = Path(directory) / "stale.md"
            text = (ROOT / HANDOFFS / "pc-s01.md").read_text(encoding="utf-8")
            stale.write_text(text.replace("| main | body |", "| main | corpus |"), encoding="utf-8")
            relative = stale.relative_to(ROOT).as_posix()
            with self.assertRaisesRegex(ValueError, "not what the counterpart"):
                study.research_handoff(ROOT, relative, "claude", ES_S01)
            plain = Path(directory) / "plain.md"
            plain.write_text("leads only\n", encoding="utf-8")
            study.research_handoff(ROOT, plain.relative_to(ROOT).as_posix(), "claude", ES_S01)
        study.research_handoff(ROOT, "none", "claude", ES_S01)
        for value in ("/etc/hostname", "../outside.md", "workflows/handoffs/missing.md"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                study.research_handoff(ROOT, value, "claude", ES_S01)

    def test_the_skeleton_names_each_interpretation_and_its_authors(self):
        text = handoff.render(ROOT, "claude", ES_S01)
        components = tomllib.loads(
            (ROOT / "src/claude" / EN_S01 / "proper-components.toml").read_text())
        for lane in components["lanes"]:
            self.assertIn(f"### Interpretation `{lane['key']}`", text)
        self.assertIn("never quote an English rendering", text)
        self.assertIn("Bellarmine | *Explanatio in Psalmos* 79", text)


class ArchitectureParityTests(unittest.TestCase):
    def fixture(self) -> tuple[Path, Path]:
        root = Path(tempfile.mkdtemp(dir=SCRATCH))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        source = ROOT / "src/claude" / EN_S01
        for document in (EN_S01, ES_S01):
            leaf = root / "src/claude" / document
            leaf.mkdir(parents=True)
            for name in ("publication.toml", "proper-components.toml"):
                shutil.copy(source / name, leaf / name)
        return root, root / "src/claude" / ES_S01

    def test_the_same_architecture_passes_and_a_moved_one_fails(self):
        root, leaf = self.fixture()
        study.architecture_parity(root, "claude", ES_S01)
        manifest = leaf / "proper-components.toml"
        text = manifest.read_text()
        first, second = "rend-the-heavens", "watch-at-the-door"
        swapped = text.replace(f'key = "{first}"', "KEY_A").replace(
            f'key = "{second}"', f'key = "{first}"').replace("KEY_A", f'key = "{second}"')
        manifest.write_text(swapped)
        with self.assertRaises(ValueError):
            study.architecture_parity(root, "claude", ES_S01)

    def test_an_english_leaf_is_never_compared(self):
        root, _ = self.fixture()
        study.architecture_parity(root, "claude", EN_S01)


class DocumentTypeLanguageTests(unittest.TestCase):
    def test_the_builtin_language_is_empty_for_the_default_language(self):
        self.assertEqual(document_types.publication_language_field(ROOT, ES_S01), "es-us")
        self.assertEqual(document_types.publication_language_field(ROOT, EN_S01), "")
        self.assertIn("language", document_types.BUILTIN_FIELDS)

    def test_templates_load_the_language_file_only_outside_the_default_language(self):
        template = ROOT / "src/common/document-types/proper-study-v1/main.template.tex"
        edition = SimpleNamespace(template=template, options={}, fields={}, regions={})
        for document, expected in ((ES_S01, True), (EN_S01, False)):
            decl = SimpleNamespace(document=document, provider="claude",
                                   leaf=ROOT / "src/claude" / document)
            with self.subTest(document=document):
                value = document_types._field(decl, edition, "language")
                self.assertEqual(bool(value), expected)
        self.assertTrue((ROOT / "src/common/propers-language-es-us.tex").is_file())
        for name in ("main", "synthesis", "homily"):
            text = (ROOT / f"src/common/document-types/proper-study-v1/{name}.template.tex").read_text()
            self.assertIn("%@ if language\n\\input{common/propers-language-@{language}}\n%@ end", text)


class ChronologyPageLanguageTests(unittest.TestCase):
    def test_spanish_fixed_text_and_english_unchanged(self):
        english = chronology_page.page_text(EN_S01, ROOT, reader=True)
        self.assertEqual(english["heading"], chronology_page.HEADING)
        self.assertEqual(english["evidence-intro"], chronology_page.EVIDENCE_INTRO_V4)
        spanish = chronology_page.page_text(ES_S01, ROOT, reader=True)
        self.assertEqual(spanish["heading"], "Fecha y lugar de los textos bíblicos")
        self.assertEqual(set(spanish["absent"]), set(english["absent"]))

    def test_an_absent_spanish_page_is_spanish_throughout(self):
        for variant in ("section", "page"):
            with self.subTest(variant=variant):
                text = chronology_page.render(None, document=ES_S01, variant=variant, root=ROOT,
                                              absent="appointment-input-pending")
                self.assertIn("\\section{Fecha y lugar de los textos bíblicos}", text)
                self.assertIn("Todavía no se fecha aquí ningún pasaje", text)
                self.assertNotIn("Scriptural Date and Location", text)
        english = chronology_page.render(None, document=EN_S01, variant="section", root=ROOT,
                                         absent="appointment-input-pending")
        self.assertIn("\\section{Scriptural Date and Location}", english)

    def test_a_language_without_page_text_is_refused(self):
        import _site_languages

        with patch.object(_site_languages, "publication_language", return_value="fr-FR"), \
                self.assertRaisesRegex(Exception, "no fixed text in fr-FR"):
            chronology_page.page_text(ES_S01, ROOT, reader=True)


class PreambleLanguageTests(unittest.TestCase):
    def test_notices_are_language_keyed_and_keep_the_checked_revision_phrase(self):
        preamble = (ROOT / "src/common/preamble.tex").read_text(encoding="utf-8")
        self.assertIn(r"\newcommand{\TriptychRevisedLabel}{Last revised (UTC):}", preamble)
        self.assertIn(r"\@namedef{TriptychRightsNoticeText@es-US}", preamble)
        label = preamble.split(r"\@namedef{TriptychRevisedLabel@es-US}{", 1)[1].split("}", 1)[0]
        self.assertIn("Last revised (UTC):", label)
        self.assertNotIn("babel", preamble.split(r"\begin{document}")[0].replace("% ", ""))
        spanish = (ROOT / "src/common/propers-language-es-us.tex").read_text(encoding="utf-8")
        self.assertIn(r"\TriptychSetLanguage{es-US}", spanish)
        self.assertNotIn(r"\usepackage", spanish)
        fmt = (ROOT / "src/common/propers-format.tex").read_text(encoding="utf-8")
        self.assertIn(r"\newenvironment{spanishwitness}[2]", fmt)
        for macro in ("tptlabelelement", "tptlabeltextreference", "tptlabelwhatitsays",
                      "tptlabelsense", "tptlabelsynthesis", "tptlabelcitation",
                      "tptlabellocation", "tptlabeldate", "tptlabelpassage",
                      "tptlabeloccurrenceplace", "tptlabelhomily"):
            self.assertEqual(spanish.count("\\renewcommand{\\" + macro + "}"), 1, macro)
        homily = (ROOT / "src/common/propers-homily.tex").read_text(encoding="utf-8")
        self.assertEqual((fmt + homily).count(r"\newcommand{\tptlabelhomily}"), 1)
        self.assertIn(r"\runninghead{\tptlabelhomily}", homily)
        self.assertIn(r"\renewcommand{\tptlabelhomily}{Homilía}", spanish)


class Spanish1962AndComponentFixesTests(unittest.TestCase):
    def test_1962_spanish_language_derivation_identity_handoff_and_chronology(self):
        self.assertEqual(study.language(ROOT, ES_TLM_01), "es-US")
        self.assertEqual(study.identity(ROOT, ES_TLM_01),
                         "es/library/traditional-latin-mass.md")
        seal = study.language_seal(ROOT, ES_TLM_01)
        self.assertEqual(seal, {
            "tag": "es-US",
            "decided": {
                "prefix": "es/",
                "edition_locale": "es-us",
                "counterpart": TLM_01,
            },
        })
        self.assertEqual(components.liturgical_family(ES_TLM_01), "roman-1962")
        self.assertEqual(
            components.derived_fields({"schema": 2}, ROOT / "src/claude" / ES_TLM_01)["calendar"],
            "roman-1962",
        )
        # Identity checker accepts es-us/ 1962 registered ids and refuses unregistered slugs or stray es/ prefixes.
        import subprocess
        ok = subprocess.run(
            [sys.executable, str(ROOT / "tools/check-proper-identity"),
             "--document", ES_TLM_01],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn(ES_TLM_01, ok.stdout)
        for bad_doc in (
            "liturgy/roman-rite/1962/es-us/propers/temporal/99-invented-sunday",
            "es/" + TLM_01,
        ):
            bad = subprocess.run(
                [sys.executable, str(ROOT / "tools/check-proper-identity"),
                 "--document", bad_doc],
                capture_output=True, text=True, cwd=ROOT,
            )
            self.assertNotEqual(bad.returncode, 0, bad_doc)
        # Handoff resolves the English 1962 counterpart cleanly.
        rendered = handoff.render(ROOT, "claude", ES_TLM_01)
        self.assertIn(f"Counterpart (en-US): `claude/{TLM_01}`", rendered)
        # Chronology wiring resolves 1962 Advent 1 identically under es-us/.
        self.assertEqual(chronology.identity_prefix(ES_TLM_01, ROOT), "01")
        self.assertEqual(chronology.mass_of(ES_TLM_01, ROOT),
                         chronology.mass_of(TLM_01, ROOT))
        self.assertEqual(chronology.appointed(ES_TLM_01, ROOT),
                         chronology.appointed(TLM_01, ROOT))
        es_dossier = chronology.dossier(ES_TLM_01, ROOT, provider="claude")
        en_dossier = chronology.dossier(TLM_01, ROOT, provider="claude")
        self.assertEqual(es_dossier.document, ES_TLM_01)
        self.assertEqual(es_dossier.calendar, "roman-1962")
        self.assertEqual(es_dossier.mass, en_dossier.mass)
        self.assertEqual(
            [(e.key, e.loci) for e in es_dossier.elements],
            [(e.key, e.loci) for e in en_dossier.elements],
        )

    def test_reference_only_contract_accepts_spanish_1962_proper(self):
        root = Path(tempfile.mkdtemp(dir=SCRATCH))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        (root / "guidance/liturgy").mkdir(parents=True)
        (root / "guidance/liturgy/propers-production-plan.md").write_text(
            f"- Authorized reference-only 2026-12-13: provider `claude`, identity `{ES_TLM_01}`.\n"
            f"- Authorized reference-only 2026-12-13: provider `claude`, identity `{ES_S01}`.\n",
            encoding="utf-8",
        )
        leaf = root / "src/claude" / ES_TLM_01
        for name in study.REFERENCE_ONLY_RECORDS:
            target = leaf / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(study.REFERENCE_ONLY_DECLARATION + "\n", encoding="utf-8")
        (leaf / "proper-components.toml").write_text(
            'schema = 2\nappointed_text_completeness = "reference-only"\n',
            encoding="utf-8",
        )
        # Authorized 1962 es-us proper must pass reference_only_contract().
        study.reference_only_contract(root, "claude", ES_TLM_01, require_manifest=True)
        # Postconciliar Spanish proper must still be refused.
        pc_leaf = root / "src/claude" / ES_S01
        (pc_leaf / "research").mkdir(parents=True)
        (pc_leaf / "proper-components.toml").write_text(
            'schema = 2\nappointed_text_completeness = "reference-only"\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "1962 proper profile"):
            study.reference_only_contract(root, "claude", ES_S01, require_manifest=True)

    def test_spanish_four_senses_labels_pass_spanish_and_fail_english(self):
        from tools.tests.test_proper_components_v2 import fixture

        def build(document: str, sense_labels: tuple[str, ...]):
            root = Path(tempfile.mkdtemp(dir=SCRATCH))
            self.addCleanup(shutil.rmtree, root, ignore_errors=True)
            data, path, provider = fixture(root)
            old_leaf = path.parent
            leaf = provider / document
            leaf.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(old_leaf), str(leaf))
            path = leaf / components.MANIFEST
            data["document"] = document
            data["calendar"] = "postconciliar" if "/postconciliar/" in document else "roman-1962"
            data["outputs"].update({
                "research": document,
                "synthesis": f"{document}-synthesis",
                "homily": f"{document}-homily",
                "web": document,
            })
            data["format_contract"] = components.FORMAT_CONTRACT
            common = root / "src/common"
            common.mkdir(parents=True, exist_ok=True)
            for name in ("preamble", "propers-format", "propers-homily", "chronology-table"):
                shutil.copyfile(ROOT / "src/common" / f"{name}.tex", common / f"{name}.tex")
            for mode, name in components.ENTRYPOINTS.items():
                entry = leaf / name
                body = entry.read_text().replace("\\input{proper/", f"\\input{{{document}/")
                if mode == "homily":
                    body = body.replace(
                        f"\\input{{{document}/sermon.tex}}",
                        f"\\begin{{properhomily}}\n\\input{{{document}/sermon.tex}}\n"
                        "\\end{properhomily}",
                    )
                body = body.replace(
                    r"\begin{document}",
                    "\\begin{document}\n\\propertitle{T}{S}{E}{O}",
                )
                imports = "\\input{common/preamble}\n\\input{common/propers-format}\n"
                if mode == "homily":
                    imports += "\\input{common/propers-homily}\n"
                entry.write_text(imports + body)
            for lane in data["lanes"]:
                (leaf / f"{lane['key']}.tex").write_text(
                    f"\\properlane{{{lane['key']}}}{{Lectura}}\n"
                    "\\subsection{Argumento}\nTexto.\n"
                    "\\begin{fourSenses}\n"
                    + "\n".join(f"\\item[{label}.] Explicación." for label in sense_labels)
                    + "\n\\end{fourSenses}\n",
                    encoding="utf-8",
                )
            return data, path, provider

        es_labels = ("Literal", "Alegórico", "Moral", "Anagógico")
        en_labels = ("Literal", "Allegorical", "Moral", "Anagogical")
        for es_doc in (ES_S01, ES_TLM_01):
            data, path, provider = build(es_doc, es_labels)
            components.audit_v2(data, path, provider)
            data_bad, path_bad, provider_bad = build(es_doc, en_labels)
            with self.assertRaisesRegex(ValueError, "four ordered sense labels"):
                components.audit_v2(data_bad, path_bad, provider_bad)
        data_en, path_en, provider_en = build(TLM_01, en_labels)
        components.audit_v2(data_en, path_en, provider_en)
        data_en_bad, path_en_bad, provider_en_bad = build(TLM_01, es_labels)
        with self.assertRaisesRegex(ValueError, "four ordered sense labels"):
            components.audit_v2(data_en_bad, path_en_bad, provider_en_bad)

    def test_research_phase_validates_renderings_toml_contents(self):
        root = Path(tempfile.mkdtemp(dir=SCRATCH))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        leaf = root / "src/claude" / ES_TLM_01
        (leaf / "research").mkdir(parents=True)
        (root / "guidance/liturgy").mkdir(parents=True)
        (root / "guidance/liturgy/propers-production-plan.md").write_text(
            f"- Authorized 2026-12-13: provider `claude`, identity `{ES_TLM_01}`.\n",
            encoding="utf-8",
        )
        ed = root / "src/sources/works/douay/bible/editions/challoner"
        ed.mkdir(parents=True)
        (ed / "edition.toml").write_text(
            'schema = 1\nrecord_type = "edition"\n'
            'id = "edition.douay.bible.challoner"\n'
            'work_id = "work.douay.bible"\nlanguage = "en-US"\n',
            encoding="utf-8",
        )
        for name in ("context.md", "scope.md", "interpretations.md"):
            (leaf / "research" / name).write_text("ok\n", encoding="utf-8")
        (leaf / "research/source-bindings.toml").write_text("bindings = []\n", encoding="utf-8")
        (leaf / "research/review-dependencies.toml").write_text("paths = []\n", encoding="utf-8")

        def run_research():
            with patch.object(study, "identity", return_value="es/library/traditional-latin-mass.md"), \
                    patch.object(study, "run"):
                study.check(root, "claude", ES_TLM_01, "research", None)

        # Corrupt (non-empty!) renderings.toml must fail in phase == "research".
        (leaf / "research/renderings.toml").write_text("not = [valid toml\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "invalid research/renderings.toml"):
            run_research()

        # Syntactically valid TOML naming an English witness must also fail.
        (leaf / "research/renderings.toml").write_text(
            'schema = 1\nrecord_type = "proper-study-renderings"\n'
            f'document = "{ES_TLM_01}"\nlanguage = "es-US"\n\n'
            '[[renderings]]\nkey = "bad-en"\nvoice = "scripture-study-text"\n'
            'language = "es"\nsource_id = "edition.douay.bible.challoner"\nlocus = "Rm 13, 11"\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "English witness"):
            run_research()

        # Valid renderings.toml passes phase == "research".
        (leaf / "research/renderings.toml").write_text(
            'schema = 1\nrecord_type = "proper-study-renderings"\n'
            f'document = "{ES_TLM_01}"\nlanguage = "es-US"\nrenderings = []\n',
            encoding="utf-8",
        )
        run_research()

    def test_source_inventory_maps_spanish_sacraments_companions(self):
        si_loader = importlib.machinery.SourceFileLoader(
            "source_inventory_es", str(ROOT / "tools/source-inventory"))
        si_spec = importlib.util.spec_from_loader(si_loader.name, si_loader)
        si = importlib.util.module_from_spec(si_spec)
        si_loader.exec_module(si)
        self.assertEqual(
            si._document_shape("theology/es-us/sacraments-at-a-glance"),
            ("inherited",
             [{"id": "theology/es-us/sacraments", "relationship": "derived-source-owner"}],
             "derived-companion"),
        )
        self.assertEqual(
            si._document_shape("liturgy/roman-rite/1962/es-us/propers/ritual/m01-nuptial-mass"),
            ("local",
             [{"id": "liturgy/roman-rite/1962/es-us/propers/ritual/m01-nuptial-mass",
               "relationship": "local"},
              {"id": "theology/es-us/sacraments", "relationship": "render-import"}],
             "canonical"),
        )

    def test_spanish_fragments_cover_both_postconciliar_and_1962(self):
        frags = ROOT / "workflows/fragments/proper-study"
        self.assertIn("liturgy/roman-rite/1962/es-us/propers/",
                      (frags / "contract-es.md").read_text(encoding="utf-8"))
        self.assertIn("Missale Romanum",
                      (frags / "resolve-context-es.md").read_text(encoding="utf-8"))
        self.assertIn("Alegórico",
                      (frags / "author-study-es.md").read_text(encoding="utf-8"))
        self.assertIn("Missale Romanum",
                      (frags / "derive-homily-es.md").read_text(encoding="utf-8"))
        install = (frags / "install-publication-es.md").read_text(encoding="utf-8")
        self.assertIn("es/library/novus-ordo-liturgy.md", install)
        self.assertIn("es/library/traditional-latin-mass.md", install)


if __name__ == "__main__":
    unittest.main()
