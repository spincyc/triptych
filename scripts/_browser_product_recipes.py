"""Offline producers for disposable browser data, with canonical input scopes.

Recipes own logical output paths. Every invocation receives an explicit empty
staging destination. The manager may stage descriptor-verified files for
ordinary builds. Cold producers receive no previous outputs.
A recipe declares only the data its producer reads: data
trees and individual files outside scripts/ and tools/. Its code is never
listed here; `_browser_product_inputs` computes each producer's code closure,
and `tools/browser-products audit` proves that the two together cover every
repository path the producer touches. Source and act-history deliberately
retain broad data scopes, and the other source-text consumers the whole source
library, until a narrower data closure has been proved. `exclude_paths` carves
out of a declared tree what the audit shows no producer opens; an excluded
path stays keyed by name (guidance/web-data.md, "What a family key covers").
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile

from _browser_products import ProductError, _validate_recipes, assert_working_output
from _browser_product_inputs import ADAPTERS
from _gzip_packs import gunzip_bytes


def _is_json_output(name: str) -> bool:
    return name.endswith(".json") or name.endswith(".json.gz")


# Neither act-history nor source-reader reads workflows/ beyond the authority
# records below (2026-11-04 audit), so new review records stale neither.
_BROAD = ["src/sources", "src/gpt", "src/claude", "src/gemini", "src/common", "web"]
# The source library preflights and loads every publication's bindings.
_LIBRARY = ["src/sources", "src/gpt", "src/claude", "src/gemini"]
# calendar-days and calendar-rubrics read the calendar directory and, through
# `_calendars.load_document` and `index_header`, the missal designator registry
# that names each calendar's book (2026-11-14). The other inventory path in
# `_calendars` (recension act ids) is reached only from `recension_problems`,
# which neither tool calls (2026-11-12 audit).
_CALENDAR = ["src/sources/calendars"]
_DESIGNATORS = ["src/sources/inventories/missal-designators-v1.toml"]
# The seven tracked Bible source work trees under src/sources/works/.
_BIBLE_WORKS = [
    "src/sources/works/catholic-church/vulgata-clementina",
    "src/sources/works/church-of-england/king-james-version",
    "src/sources/works/convocation-of-canterbury/revised-version",
    "src/sources/works/ebible-org/world-english-bible",
    "src/sources/works/english-college-of-douay/douay-rheims-bible",
    "src/sources/works/felix-torres-amat/sagrada-biblia",
    "src/sources/works/ronald-conte/catholic-public-domain-version",
]
# The 29 source work trees referenced by src/sources/inventories/*-ordo-missae-v1.toml.
_ORDINARY_WORKS = [
    "src/sources/works/anonymous/antiphonarium-wroclaw-r503",
    "src/sources/works/anselm-schott/das-vollstandige-romische-messbuch",
    "src/sources/works/archdiocese-of-milan/missale-ambrosianum",
    "src/sources/works/catholic-church/breviarium-romanum",
    "src/sources/works/catholic-church/missale-romanum",
    "src/sources/works/catholic-church/vulgata-clementina",
    "src/sources/works/eugene-cummiskey/roman-missal-english-laity",
    "src/sources/works/francis-xavier-lasance/the-new-roman-missal",
    "src/sources/works/gaspar-lefebvre/daily-missal-with-vespers",
    "src/sources/works/holy-see/notitiae",
    "src/sources/works/international-commission-on-english-in-the-liturgy/music-for-the-roman-missal",
    "src/sources/works/remigio-vilarino/devocionario-completo",
    "src/sources/works/triptych/english-completion-20261029-ordinary-chrism",
    "src/sources/works/triptych/english-completion-20261029-ordinary-joseph",
    "src/sources/works/triptych/english-completion-20261029-ordinary-joseph-preface-may1",
    "src/sources/works/triptych/english-completion-20261030-kyrie-sixfold-study-arrangement",
    "src/sources/works/triptych/ordinary-study-spanish",
    "src/sources/works/triptych/postconciliar-coldrev-2026-11-25-ordinary-qpd",
    "src/sources/works/triptych/postconciliar-coldrev-2026-11-25-prefaces",
    "src/sources/works/triptych/postconciliar-common-communicantes-study-english-20261030",
    "src/sources/works/triptych/postconciliar-kyrie-greek-study-arrangement",
    "src/sources/works/triptych/postconciliar-ordinary-ancient-frames-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-domine-qui-dixisti-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-fraction-perceptio-study-english-20261114",
    "src/sources/works/triptych/postconciliar-ordinary-lava-me-study-english-20261112",
    "src/sources/works/triptych/postconciliar-ordinary-peace-invitation-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-supplices-study-english-20261030",
    "src/sources/works/triptych/roman-1962-ordinary-editorial-projection",
    "src/sources/works/triptych/roman-1962-ordinary-preface-rubrics-study-english-20261114",
]
# The 32 work trees read by scriptural_date_location / web-editions / documents:
# the 7 Bible works plus the works cited in src/sources/chronology/**/*.yaml.
_CHRONOLOGY_AND_BIBLE_WORKS = sorted({
    *_BIBLE_WORKS,
    "src/sources/works/augustine/de-consensu-evangelistarum",
    "src/sources/works/augustine/enarrationes-in-psalmos",
    "src/sources/works/catholic-encyclopedia/alphabetical-index",
    "src/sources/works/catholic-encyclopedia/volume-1",
    "src/sources/works/catholic-encyclopedia/volume-2",
    "src/sources/works/catholic-encyclopedia/volume-3",
    "src/sources/works/catholic-encyclopedia/volume-4",
    "src/sources/works/catholic-encyclopedia/volume-5",
    "src/sources/works/catholic-encyclopedia/volume-6",
    "src/sources/works/catholic-encyclopedia/volume-7",
    "src/sources/works/catholic-encyclopedia/volume-8",
    "src/sources/works/catholic-encyclopedia/volume-9",
    "src/sources/works/catholic-encyclopedia/volume-10",
    "src/sources/works/catholic-encyclopedia/volume-11",
    "src/sources/works/catholic-encyclopedia/volume-12",
    "src/sources/works/catholic-encyclopedia/volume-13",
    "src/sources/works/catholic-encyclopedia/volume-14",
    "src/sources/works/catholic-encyclopedia/volume-15",
    "src/sources/works/cornelius-a-lapide/commentaria-in-omnes-divi-pauli-epistolas",
    "src/sources/works/eusebius/ecclesiastical-history",
    "src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary",
    "src/sources/works/jerome/de-viris-illustribus",
    "src/sources/works/pontifical-biblical-commission/de-auctore-tempore-et-veritate-evangeliorum-marci-et-lucae",
    "src/sources/works/robert-bellarmine/commentary-on-the-book-of-psalms",
    "src/sources/works/united-states-conference-of-catholic-bishops/new-american-bible-revised-edition",
})
# The 44 source work trees referenced by sanctuary-dictionary source notes.
_SANCTUARY_WORKS = [
    "src/sources/works/adrian-fortescue/ceremonies-of-the-roman-rite-described",
    "src/sources/works/benziger-brothers/catalogue-of-vestments-banners-and-regalia",
    "src/sources/works/benziger-brothers/church-goods-catalogue",
    "src/sources/works/catholic-church/caeremoniale-episcoporum",
    "src/sources/works/catholic-church/codex-iuris-canonici-1917",
    "src/sources/works/catholic-church/graduale-romanum",
    "src/sources/works/catholic-church/missale-romanum",
    "src/sources/works/catholic-church/ordo-hebdomadae-sanctae-instauratus",
    "src/sources/works/catholic-church/pontificale-romanum",
    "src/sources/works/catholic-church/rituale-romanum",
    "src/sources/works/catholic-church/rubricae-breviarii-et-missalis-romani",
    "src/sources/works/catholic-encyclopedia/volume-3",
    "src/sources/works/catholic-encyclopedia/volume-4",
    "src/sources/works/catholic-encyclopedia/volume-9",
    "src/sources/works/catholic-encyclopedia/volume-13",
    "src/sources/works/gabriel-chow-hoi-yan/basilicas-historical-and-canonical-development",
    "src/sources/works/gorham-manufacturing-company/ecclesiastical-department",
    "src/sources/works/holy-see/acta-apostolicae-sedis",
    "src/sources/works/immanuel-moses-casanowicz/collections-of-objects-of-religious-ceremonial",
    "src/sources/works/joseph-braun/die-liturgische-gewandung",
    "src/sources/works/joseph-braun/handbuch-der-paramentik",
    "src/sources/works/library-of-congress/roman-catholic-cathedral-of-baltimore-archbishops-throne",
    "src/sources/works/maximilian775/bishop-watterson-bugia-photograph",
    "src/sources/works/metropolitan-museum-of-art/censer-464340",
    "src/sources/works/metropolitan-museum-of-art/chalice-and-paten-463080",
    "src/sources/works/metropolitan-museum-of-art/chasuble-226962",
    "src/sources/works/metropolitan-museum-of-art/chasuble-stole-and-maniple-157834",
    "src/sources/works/metropolitan-museum-of-art/crozier-with-lamb-of-god-471458",
    "src/sources/works/metropolitan-museum-of-art/crucifix-469881",
    "src/sources/works/metropolitan-museum-of-art/cruet-467483",
    "src/sources/works/metropolitan-museum-of-art/faldstool-193332",
    "src/sources/works/metropolitan-museum-of-art/incense-boat-and-spoon-236950",
    "src/sources/works/metropolitan-museum-of-art/lavabo-basin-188520",
    "src/sources/works/metropolitan-museum-of-art/maniple-226963",
    "src/sources/works/metropolitan-museum-of-art/mitre-227306",
    "src/sources/works/metropolitan-museum-of-art/pair-of-altar-cruets-200141",
    "src/sources/works/metropolitan-museum-of-art/stole-226965",
    "src/sources/works/nikolaus-gihr/the-holy-sacrifice-of-the-mass",
    "src/sources/works/papal-documents/1918-08-19-papal-benedict-xv-hf-ben-xv-apl-19180819-molis-amplitudine-26509386",
    "src/sources/works/sailko/pisa-pontifical-sandals-photograph",
    "src/sources/works/thomas-aquinas/summa-theologiae",
    "src/sources/works/united-states-patent-office/patent-717186",
    "src/sources/works/william-durandus/rationale-divinorum-officiorum",
    "src/sources/works/william-j-hirten-company/hirten-church-goods",
]
_PUBLICATION_SOURCES = [
    "src/gpt",
    "src/claude",
    "src/gemini",
    "src/common",
    "src/sources/bibles",
    "src/sources/calendars",
    "src/sources/chronology",
    *sorted({*_CHRONOLOGY_AND_BIBLE_WORKS, *_SANCTUARY_WORKS}),
]
# Provider review and bookkeeping records: what each publication passed, how
# its sources were classified, and the source-family migration ledger. They
# change with nearly every publication, and no producer opens them: no code
# closure names them, and the source library's tree walk only lists and
# probes them (2026-11-12 audit). An exclusion keeps their names in the key.
_REVIEW_RECORDS = [
    "src/sources/inventories/classification-review-v1.toml",
    "src/sources/inventories/claude-classification-review-v1.toml",
    "src/sources/inventories/claude-publications-v1.toml",
    "src/sources/inventories/gemini-classification-review-v1.toml",
    "src/sources/inventories/gemini-publications-v1.toml",
    "src/sources/inventories/publications-v1.toml",
    "src/sources/inventories/source-family-migration-v1.toml",
]
# Provider run archives under a leaf's evaluations/: the source library stops
# at evaluations/ during preflight, binding discovery, and cache fingerprinting,
# and no producer opens or lists files beneath them.
_EVALUATION_ARCHIVES = [
    "src/gpt/**/evaluations",
    "src/claude/**/evaluations",
    "src/gemini/**/evaluations",
]
# Reviewed authority records the proper text pipeline reads by fixed path.
_LATIN_AUTHORITIES = [
    "workflows/reviews/missal-reader-resume-2026-11-12/roman-six/finite-latin-authority-v4.json",
    "workflows/reviews/missal-reader-completion-2026-10-26/gregem-damasus-qualified-rights-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/finite-latin-authority-v6.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-six/finite-latin-authority.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-six/root-code-adoption.json",
    "workflows/reviews/modern-source-completion-2026-11-13/ordinary-time-six/root-source-admission.json",
    "workflows/reviews/modern-source-completion-2026-11-13/ordinary-time-six/independent-latin-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/finite-latin-authority.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/code-runtime-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/source-contract-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/body-merits-adoption.json",
]
_EXECUTION_AUTHORITIES = [
    "workflows/reviews/reader-completion-2026-10-26/finite-name-two-authority.json",
    "workflows/reviews/reader-completion-2026-10-26/finite-name-two-root-adoption.json",
    "workflows/reviews/reader-completion-2026-10-26/oration-execution-six-authority.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v2.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v4.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v5.json",
    "workflows/reviews/missal-english-completion-2026-11-12/postconciliar/lent-two-orations/actor-authority-v1.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/1946-formula-metadata-successor-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/data-source-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/final-authority-successor-delta.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-source-frame-rebindings.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-source-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-spirit-metadata-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-spirit-source-hooks.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/same-witness-formula-derivations.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/same-witness-formula-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/translation-binding-locator-successor-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/pius-secret/independent-family-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/pius-secret/source-family-proposal.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/ferial-three/evidence/recipient-carrier-english-amendment.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/ferial-three/evidence/recipient-carrier-source-amendment.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/activation-plan.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/holy-name-locator-declaration.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-1.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-2.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-3.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-selected-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/latin-correction-declarations.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/root-admission.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/source-metadata-successor.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/oration-endings/study-conclusions/modern-legacy-26-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/oration-endings/study-conclusions/roman-study-3-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/expression-merits-admission.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/selected-source-comparison.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/source-and-english-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/roman-six/source-and-english-review.json",
]


# Reader lookup metadata derived from the publication inputs. Full publication
# derivations are independent of it, and keying its bytes would bind release
# receipts back into themselves through broad source scopes, so every family
# whose trees hold it keys it by name alone.
_READER_INDEX = "src/index"


def _recipe(identifier, prefix, argv, trees, files=(), *, excludes=(), delivery):
    holds_index = any(_READER_INDEX.startswith(tree + "/") for tree in trees)
    holds_gpt = any(tree == "src/gpt" or "src/gpt".startswith(tree + "/") for tree in trees)
    holds_claude = any(tree == "src/claude" or "src/claude".startswith(tree + "/") for tree in trees)
    holds_gemini = any(tree == "src/gemini" or "src/gemini".startswith(tree + "/") for tree in trees)
    eval_excludes = [
        *(["src/gpt/**/evaluations"] if holds_gpt else []),
        *(["src/claude/**/evaluations"] if holds_claude else []),
        *(["src/gemini/**/evaluations"] if holds_gemini else []),
    ]
    return {
        "id": identifier, "version": 1, "output_prefixes": [prefix],
        "argv": argv, "input_trees": list(trees), "input_files": list(files),
        "exclude_paths": [*excludes, *eval_excludes, *([_READER_INDEX] if holds_index else [])],
        "delivery": delivery,
    }


# Tokens are expanded as complete argv entries, never as shell text. Options
# that determine corpus membership or civil dates are explicit and timeless.
RECIPES = (
    # `index-bible manifest` takes its editions from code and checks only that
    # each edition's chapter directory exists.
    _recipe("bibles", "bibles.json", ["tools/index-bible", "manifest", "--bible-root", "{root}/src/sources/bibles"], ["src/sources/bibles"], delivery="browser-data"),
    _recipe("encyclicals", "encyclicals", ["scripts/_encyclicals.py", "--root", "{root}", "structure"],
            ["src/sources/papal-documents", "release/papal-documents"], ["release/papal-documents.json"], delivery="browser-data"),
    _recipe("act-history", "structure/act-history", ["tools/act-history", "structure"], _BROAD,
            ["guidance/liturgical-text-publication-policy.md"], excludes=_REVIEW_RECORDS, delivery="browser-data"),
    _recipe("calendar", "structure/calendar", ["tools/calendar-days", "structure", "--root", "{root}/src/sources/calendars", "--first", "2020", "--last", "2120"], _CALENDAR, _DESIGNATORS, delivery="browser-data"),
    _recipe("catena", "structure/catena", ["scripts/_catena.py", "--root", "{root}", "structure"],
            ["src/sources/bibles", "src/sources/commentary", "src/sources/works"],
            ["src/web/browser/catena/catena-model.js",
             "src/sources/inventories/author-standing-v1.toml",
             "src/sources/inventories/noncommercial-permissions-v1.json"], delivery="browser-data"),
    # Assembly resolves provider-owned inputs, shared common files, and only
    # the chronology/calendar/Bible sources used by Scriptural Date and Location;
    # its postconciliar projection and language resolution also read the fixed
    # registry authority, site language table, and catalogue model.
    _recipe("documents", "structure/documents", ["tools/document-library", "structure"],
            [*_PUBLICATION_SOURCES, "web", "workflows/fragments", "workflows/pipelines", "workflows/schema", "release/publications"],
            ["src/web/browser/texts/catalogue-model.js", *_DESIGNATORS,
             "guidance/liturgy/postconciliar-propers-registry.md", "release/site-languages.toml"],
            delivery="browser-data"),
    _recipe("ordinary", "structure/ordinary", ["tools/mass-ordinary", "structure", "--root", "{root}/src/sources"],
            ["src/sources/calendars", "src/sources/inventories", *_ORDINARY_WORKS],
            excludes=_REVIEW_RECORDS, delivery="browser-data"),
    _recipe("paragraphs", "structure/paragraphs", ["scripts/_catena.py", "--root", "{root}", "paragraphs"],
            ["src/sources/bibles/clementine-vulgate", *_BIBLE_WORKS], delivery="browser-data"),
    _recipe("propers", "structure/propers", ["tools/mass-propers", "structure", "--root", "{root}/src/sources/calendars"], _LIBRARY,
            [*_LATIN_AUTHORITIES, *_EXECUTION_AUTHORITIES], excludes=_REVIEW_RECORDS, delivery="browser-data"),
    _recipe("readings", "structure/readings", ["tools/reading-plan", "structure", "--root", "{root}/src/sources/reading-plans"],
            ["src/sources/reading-plans", *_BIBLE_WORKS], delivery="browser-data"),
    _recipe("rubrics", "structure/rubrics", ["tools/calendar-rubrics", "structure", "--root", "{root}/src/sources/calendars"], _CALENDAR, _DESIGNATORS, delivery="browser-data"),
    _recipe("sources", "structure/sources", ["tools/source-reader", "structure", "--strict"], _BROAD,
            _LATIN_AUTHORITIES, excludes=_REVIEW_RECORDS, delivery="browser-data"),
    # Every web reader's Markdown, converted at build time from canonical TeX
    # (guidance/web-editions.md). Consumed by the site build, never published as
    # browser data; the pinned Pandoc lock lives under src/common.
    # Release records decide each reader's publication status, so they are
    # inputs too (the cold audit found the read).
    _recipe("web-editions", "web-editions", ["tools/web-edition", "products"],
            [*_PUBLICATION_SOURCES, "release/publications"],
            [*_DESIGNATORS, "guidance/liturgy/postconciliar-propers-registry.md", "release/site-languages.toml"],
            delivery="site-build"),
)


class RecipeError(ProductError):
    """A cold producer could not derive its complete declared family."""


_COLD_INPUT_GUARD = r'''
import os
import sys

_original_root = os.path.join(sys.argv[1], "release", "papal-documents", "inputs")
_original_roots = (os.path.abspath(_original_root), os.path.realpath(_original_root))

def _guard_original(path, directory=None):
    if isinstance(path, int):
        return
    path = os.fsdecode(path)
    if not os.path.isabs(path):
        if directory is None:
            path = os.path.join(os.getcwd(), path)
        else:
            try:
                parent = os.readlink("/proc/self/fd/" + str(directory))
            except OSError as error:
                raise PermissionError("cold producer cannot resolve a descriptor-relative input") from error
            path = os.path.join(parent, path)
    candidates = (os.path.abspath(path), os.path.realpath(path))
    if any(candidate == root or candidate.startswith(root + os.sep)
           for candidate in candidates for root in _original_roots):
        raise PermissionError("cold producer may not open historical input originals; use attested input-records")

def _audit_original(event, arguments):
    if event == "open":
        _guard_original(arguments[0])

_system_open = os.open
def _descriptor_open(path, flags, mode=0o777, *, dir_fd=None):
    _guard_original(path, dir_fd)
    return _system_open(path, flags, mode, dir_fd=dir_fd)

os.open = _descriptor_open
sys.addaudithook(_audit_original)
'''


def _owned(name: str, recipe: dict) -> bool:
    return any(name == prefix or name.startswith(prefix + "/")
               for prefix in recipe["output_prefixes"])


def _files(out: Path) -> set[str]:
    found = set()
    for path in out.rglob("*"):
        if path.is_symlink():
            raise RecipeError(f"producer output is a symlink: {path.relative_to(out)}")
        if path.is_dir():
            continue
        if not path.is_file() or not _is_json_output(path.name):
            raise RecipeError(f"producer output is not a regular JSON file: {path.relative_to(out)}")
        found.add(path.relative_to(out).as_posix())
    return found


def _command(root: Path, out: Path, recipe: dict, *, cached_editions=None,
             cached_source_packs: dict[str, Path] | None = None, reader_jobs=None):
    arguments = [value.replace("{root}", str(root)).replace("{out}", str(out)) for value in recipe["argv"]]
    arguments[0] = str(root / arguments[0])
    if reader_jobs is not None:
        arguments.extend(["--jobs", str(reader_jobs)])
    if "--out" not in arguments:
        arguments.extend(["--out", str(out)])
    program = _COLD_INPUT_GUARD + (
        "\nimport runpy\n"
        "tool_arguments = sys.argv[2:]\n"
        "sys.path.insert(0, os.path.dirname(tool_arguments[0]))\n"
        "sys.argv = tool_arguments\n"
        "runpy.run_path(tool_arguments[0], run_name='__main__')\n"
    )
    command = [sys.executable, "-B", "-c", program, str(root), *arguments]
    stdin = None
    if cached_editions:
        # The manager authenticated these bytes under the cache lock. Give
        # them only to this build's web producer; a cold producer never opens
        # a cache or inherits any of the manager's Python state.
        program = _COLD_INPUT_GUARD + """
import json, runpy
from pathlib import Path
owner = runpy.run_path(sys.argv[2])
cached = {path: text.encode("utf-8") for path, text in json.load(sys.stdin).items()}
print(json.dumps(owner["build_products"](Path(sys.argv[3]), cached=cached)))
"""
        command = [sys.executable, "-B", "-c", program, str(root), arguments[0], str(out)]
        stdin = json.dumps({name: body.decode("utf-8") for name, body in cached_editions.items()}, ensure_ascii=False)
    if cached_source_packs:
        if recipe["id"] != "sources" or cached_editions:
            raise RecipeError("only Sources can receive staged source packs")
        # Pass paths to private, verified copies. The producer consumes one
        # pack at a time and compares its contents with its fresh projection.
        program = _COLD_INPUT_GUARD + """
import json, runpy
from pathlib import Path
sys.argv = sys.argv[2:]
sys.path.insert(0, os.path.dirname(sys.argv[0]))
owner = runpy.run_path(sys.argv[0])
packs = {name: Path(path) for name, path in json.load(sys.stdin).items()}
raise SystemExit(owner["main"](sys.argv[1:], cached_source_packs=packs))
"""
        command = [sys.executable, "-B", "-c", program, str(root), *arguments]
        stdin = json.dumps({name: str(path) for name, path in cached_source_packs.items()})
    if recipe["id"] in ADAPTERS:
        # The owning replay supplies fresh isolated source parsers without
        # consulting the former installed projection.
        # The adapter module is part of the family's code closure.
        adapter = Path(ADAPTERS[recipe["id"]])
        program = _COLD_INPUT_GUARD + "\n" + (
            "from pathlib import Path; import sys; "
            f"sys.path.insert(0,str(Path(sys.argv[1])/{adapter.parent.as_posix()!r})); "
            f"from {adapter.stem} import _replay; "
            "_replay(Path(sys.argv[1]),Path(sys.argv[2]))"
        )
        command = [sys.executable, "-B", "-c", program, str(root), str(out)]
    return command, stdin


def _run_graph(root, state, selected, order, environment, workers, web_reader_jobs,
               cached_editions, cached_source_packs):
    for recipe in selected:
        name = recipe["id"]
        command, stdin = _command(
            root, state / name, recipe,
            cached_editions=cached_editions if name == "web-editions" else None,
            reader_jobs=web_reader_jobs if name == "web-editions" else None,
            cached_source_packs=cached_source_packs if name == "sources" else None,
        )
        (state / f"{name}.argv").write_text(json.dumps(command), encoding="utf-8")
        (state / f"{name}.stdin").write_text(stdin or "", encoding="utf-8")
        del stdin
    # The manager owns the pass budget. Never inherit command-line variable
    # overrides, unrelated makefiles, stale jobserver descriptors or -n.
    env = {**environment, "TRIPTYCH_PYTHON": sys.executable, "TRIPTYCH_ROOT": str(root)}
    for key in ("MAKEFLAGS", "MAKEFILES", "MFLAGS", "GNUMAKEFLAGS", "MAKELEVEL"):
        env.pop(key, None)
    graph = Path(__file__).with_name("browser-families.mk").resolve()
    finished = subprocess.run(
        ["make", "-rRk", "--no-print-directory", "-f", str(graph), f"-j{workers}",
         *(recipe["id"] + ".done" for recipe in order)],
        cwd=state, env=env, text=True, capture_output=True, check=False)
    # A failed prerequisite can leave another target unattempted. Report an
    # actual producer failure first, always in declaration order.
    for recipe in selected:
        name = recipe["id"]
        if (state / f"{name}.done").exists():
            continue
        for suffix in ("stderr", "stdout"):
            path = state / f"{name}.{suffix}"
            if path.exists() and path.stat().st_size:
                with path.open("rb") as stream:
                    stream.seek(max(0, path.stat().st_size - 12000))
                    detail = stream.read().decode("utf-8", "replace").strip()
                raise RecipeError(f"{name} producer failed: {detail[-3000:]}")
    if finished.returncode or any(not (state / (r["id"] + ".done")).exists() for r in selected):
        raise RecipeError(f"browser family build failed: {finished.stderr[-3000:]}")
    if cached_editions:
        print(f"web-editions: {(state / 'web-editions.stdout').read_text().strip()}", file=sys.stderr, flush=True)
    if cached_source_packs:
        print(f"sources: reused {len(cached_source_packs)} verified packs", file=sys.stderr, flush=True)


def generate(root: Path, out: Path, product_ids=None, *, environment=None, cached_editions=None,
             cached_source_packs: dict[str, Path] | None = None, record_jobs=None) -> dict:
    """Derive selected families offline; omitted families never enter staging.

    Cross-layer checks consume product dependencies only after generation.
    None of these structure writers needs another browser family to exist.
    Source parsers may share newly populated process caches, but inherited
    stat-keyed disk caches and stale Python bytecode cannot seed a cold build.
    `environment` adds variables for an observer such as the input audit; it
    cannot re-enable a cache or bytecode this function disables. A recording
    pass shares its assigned CPU budget between families and reader conversions.
    """
    if record_jobs is not None and cached_source_packs:
        raise RecipeError("a recording pass requires cold source packs")
    if record_jobs is not None and (record_jobs < 1 or cached_editions):
        raise RecipeError("a recording pass requires a positive job budget and cold editions")
    _validate_recipes(list(RECIPES))
    root, out = Path(root).resolve(), Path(out).absolute()
    if out.is_symlink() or out == root / "src/web/data":
        raise RecipeError("cold generation requires a separate unsealed staging root")
    out = assert_working_output(root, out)
    if out.exists() and any(out.iterdir()):
        raise RecipeError("cold generation requires an empty staging root")
    requested = {recipe["id"] for recipe in RECIPES} if product_ids is None else set(product_ids)
    unknown = requested - {recipe["id"] for recipe in RECIPES}
    if unknown:
        raise RecipeError(f"unknown browser product families: {', '.join(sorted(unknown))}")
    if not requested:
        raise RecipeError("select at least one browser product family")
    out.mkdir(parents=True, exist_ok=True)
    summaries = []
    scratch = root / ".scratch/browser-product-recipes"
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cold-", dir=scratch) as state:
        environment = {
            **os.environ, **(environment or {}), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0",
            "PYTHONPYCACHEPREFIX": str(Path(state) / ("python-" + secrets.token_hex(12))),
            "TRIPTYCH_CORPUS_CACHE": "0", "TRIPTYCH_YAML_CACHE": "0",
            "TRIPTYCH_CONTAINMENT_CACHE": "0",
            "TRIPTYCH_LIBRARY_CACHE": "0",
            "TRIPTYCH_LIBRARY_CACHE_DIR": str(Path(state) / "library"),
            "TRIPTYCH_SOURCE_LIBRARY_CACHE": "0", "LC_ALL": "C.UTF-8", "TZ": "UTC",
        }
        selected = [recipe for recipe in RECIPES if recipe["id"] in requested]
        for recipe in selected:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", recipe["id"]):
                raise RecipeError("unsafe browser family target")
            (Path(state) / recipe["id"]).mkdir()
        # Each family is its own offline process writing its own staging
        # directory, so they run side by side: most are single-threaded, and
        # run one after another they left all but one core idle. Collection
        # stays in recipe order, so which failure is reported, and everything
        # moved into `out`, does not depend on scheduling.
        # Start the longest producers first (LPT) so web-editions, act-history,
        # propers, and documents overlap immediately instead of forming a tail,
        # while bounding concurrent producer processes so cold builds never
        # launch 13 heavy families and dozens of nested forks simultaneously.
        priority = {
            name: index
            for index, name in enumerate((
                "web-editions", "act-history", "propers", "documents",
                "sources", "catena", "encyclicals", "readings", "paragraphs",
            ))
        }
        order = sorted(selected, key=lambda recipe: priority.get(recipe["id"], len(priority)))
        if record_jobs is not None:
            workers = min(3, record_jobs, len(selected))
            # Reader forks get their explicit slots below. Nested projection
            # pools inside any one child must not claim those slots again.
            environment["PYTHON_CPU_COUNT"] = "1"
            web_reader_jobs = record_jobs - workers + 1
        else:
            workers = min(3, len(selected))
            web_reader_jobs = None
            if len(selected) > 1:
                counter = getattr(os, "process_cpu_count", None) or os.cpu_count
                available = (counter() if callable(counter) else None) or 4
                workers = min(workers, available)
                environment["PYTHON_CPU_COUNT"] = "1"
                if not cached_editions:
                    web_reader_jobs = max(1, min(4, available - workers + 1))
        _run_graph(root, Path(state), selected, order, environment, workers,
                   web_reader_jobs, cached_editions, cached_source_packs)
        for recipe in selected:
            family_out = Path(state) / recipe["id"]
            emitted = _files(family_out)
            if not emitted or any(not _owned(name, recipe) for name in emitted):
                raise RecipeError(f"{recipe['id']} emitted no complete family or wrote outside its owned paths")
            # Parsing is bounded by the actual emitted family and rejects a
            # successful command that wrote malformed or non-finite JSON.
            for name in sorted(emitted):
                source, target = family_out / name, out / name
                json.loads(
                    gunzip_bytes(source.read_bytes()),
                    parse_constant=lambda value: (_ for _ in ()).throw(RecipeError(f"invalid JSON number {value}")),
                )
                if target.exists() or target.is_symlink():
                    raise RecipeError(f"producer output overlaps another family: {name}")
                target.parent.mkdir(parents=True, exist_ok=True)
                source.rename(target)
            summaries.append({"id": recipe["id"], "files": len(emitted)})
    return {"products": summaries, "files": sum(item["files"] for item in summaries)}
