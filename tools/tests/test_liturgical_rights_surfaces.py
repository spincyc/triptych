#!/usr/bin/env python3
"""One rights boundary for source payloads, CLI, browser data, and downloads.

The ICEL web permission is surface-specific.  It does not clear the same words
for a public Git corpus, a command-line export, a PDF, or another downloadable
file.  These checks deliberately cross those seams: a green browser test is not
enough if the tracked TSV or the JSON behind the browser still distributes the
text.

This file contains no protected liturgical wording.  The synthetic CLI marker
is project-created test prose, and registered protected artifacts are compared
by digest rather than copied or quoted.
"""

from __future__ import annotations

import csv
import functools
import gzip
import hashlib
import importlib.machinery
import importlib.util
from html.parser import HTMLParser
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import tomllib
import unicodedata
import unittest
import zipfile
from collections import defaultdict
from pathlib import Path
from unittest import mock

import yaml


sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _scanning import markers_for, present  # noqa: E402
from _tooling import code_fingerprint, prune_cache  # noqa: E402
import _artifact_store  # noqa: E402
import _qualified_public_domain  # noqa: E402
import _reviewed_permissions  # noqa: E402
from _gzip_packs import bucket_name  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, data_file, read_json

ROOT = Path(__file__).resolve().parents[2]
TPT = ROOT / "tools" / "tpt"
STRUCTURE_ROOT = browser_data_root(ROOT) / 'structure'


def repository_relative(path: Path) -> Path:
    """Keep generated-product diagnostics in their logical source namespace."""
    if path.is_relative_to(STRUCTURE_ROOT):
        return Path("src/web/data/structure") / path.relative_to(STRUCTURE_ROOT)
    return path.relative_to(ROOT)

WORKS_ROOT = ROOT / "src" / "sources" / "works"
ICEL_MARKER = "international-commission-on-english-in-the-liturgy"
FDLC_ROOT = WORKS_ROOT / "federation-of-diocesan-liturgical-commissions"
FDLC_WORK_ROOT = FDLC_ROOT / "mystagogical-reflections"
FDLC_PUBLIC_PREFIX = (
    "structure/sources/editions/federation-of-diocesan-liturgical-commissions/"
)
FDLC_INVENTORY = (
    ROOT
    / "src"
    / "sources"
    / "inventories"
    / "postconciliar-proper-translations-v1.toml"
)
PALM_SIMPLE_TARGET = {
    "mass": "palm-sunday",
    "form_id": "main",
    "proper": "Entrance Antiphon",
    "cycle": "all",
    "occurrence": 1,
    "lang": "en",
    "extent": "body",
}
PALM_SIMPLE_ARTIFACT_ID = (
    "artifact.catholic-church.missale-romanum."
    "2010-english-icel-antiphonary.antiphonary-pdf"
)
PALM_SIMPLE_PASSAGE_ID = (
    "passage.catholic-church.missale-romanum."
    "2010-english-icel-antiphonary.palm-sunday-simple-entrance-antiphon"
)
PALM_SIMPLE_QUARANTINE_SHA256 = (
    "97c5d65a965496e7ebfba0a648fccc74ca1186ef749f9fd187a2eb67bb9a2f39"
)
PALM_SIMPLE_NORMALIZED_SHA256 = (
    "b4e46f9f34f83ab1b03896286121a8dc9e1216b2971342e85bc18f5ab17a97d6"
)
PALM_PROCESSION_PASSAGE = (
    WORKS_ROOT
    / "catholic-church"
    / "missale-romanum"
    / "editions"
    / "2010-english-icel-antiphonary"
    / "passages"
    / "palm-sunday-procession-antiphons.toml"
)
PALM_PROCESSION_PASSAGE_ID = (
    "passage.catholic-church.missale-romanum."
    "2010-english-icel-antiphonary.palm-sunday-procession-antiphons"
)
FALSE_ICEL_ACCLAMATION_CANDIDATES = (
    (
        {
            "mass": "nativity",
            "form_id": "vigil",
            "proper": "Gospel Acclamation",
            "cycle": "all",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-22",
        "b28bd6ca37e6237891bc4c8ee03e3f68795f003045668063236ed9c19c77841c",
        "f687f09cd2d051e7a7575aa9e9cd8a9ea1f4ba3307a2b1fdf7bcb26fe3be1dc5",
    ),
    (
        {
            "mass": "nativity",
            "form_id": "day",
            "proper": "Gospel Acclamation",
            "cycle": "all",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-22",
        "04de0ebcfcf1d4b68067929a01fd20e3f2c1d4dc1640f67fae4f3db4228c5c44",
        "6296347f30892dde8f444d8fa29c8a41bd8c78c5f5632b51c8adf8dfeea97d82",
    ),
    (
        {
            "mass": "pentecost",
            "form_id": "vigil",
            "proper": "Gospel Acclamation",
            "cycle": "all",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-23",
        "19670034a81d3299012feb659a2fd9cef2997d185e5852ce10164c6e61b066a9",
        "7822423cea525979f816d5eb6c2b80797a8d59e1af8c052ae6cb15188b700bcc",
    ),
    (
        {
            "mass": "pentecost",
            "form_id": "day",
            "proper": "Gospel Acclamation",
            "cycle": "all",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-23",
        "19670034a81d3299012feb659a2fd9cef2997d185e5852ce10164c6e61b066a9",
        "7822423cea525979f816d5eb6c2b80797a8d59e1af8c052ae6cb15188b700bcc",
    ),
    (
        {
            "mass": "easter-3",
            "form_id": "main",
            "proper": "Gospel Acclamation",
            "cycle": "C",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-22",
        "763779437d55a920bde233ec984b228862f77015c32c944475935555139c0e43",
        "3038efc01f0f7b132cc7d03b53fff17d7d2e7b3a0950dc8e7243295de4b87e12",
    ),
    (
        {
            "mass": "ot-15",
            "form_id": "main",
            "proper": "Gospel Acclamation",
            "cycle": "A",
            "occurrence": 1,
            "lang": "en",
            "extent": "body",
        },
        "liturgies-net-2026-08-23",
        "d240fe86bbe050283938f40d3a438f6172827fcb54ce882a7de32b77ca03ac6f",
        "f476f52b0daaf15d1a73f2f722c4cab51e5a84f23e5ff2a2bcf6b46d56928e01",
    ),
)
FALSE_ICEL_ACCLAMATION_SHA256 = frozenset(
    normalized_digest
    for _, _, _, normalized_digest in FALSE_ICEL_ACCLAMATION_CANDIDATES
)
POSTCONC_QUARANTINE_SHA256 = FALSE_ICEL_ACCLAMATION_SHA256 | {
    PALM_SIMPLE_NORMALIZED_SHA256
}


def _admitted_latin_releases() -> frozenset[str]:
    """Quarantined words a public-domain Latin witness admits for that target.

    The liturgies.net body for Easter III's Year C acclamation was the Latin
    verse itself, labelled as ICEL English. The Latin provenance sidecar later
    admitted those exact words for the same target from Lasance 1945, word-exact
    to OLM 1981 n. 48C, as the Latin body. Only such an exact same-target,
    public-domain, CLI- and download-permitted row releases a digest, and the
    release is pinned below so that it cannot grow without review.
    """
    rows = tomllib.loads(
        (ROOT / "src/sources/inventories/postconciliar-proper-latin-provenance-v1.toml")
        .read_text(encoding="utf-8")
    )["entries"]
    released = set()
    for target, _, _, digest in FALSE_ICEL_ACCLAMATION_CANDIDATES:
        for row in rows:
            if (row.get("mass") == target["mass"] and row.get("proper") == target["proper"]
                    and row.get("cycle") == target["cycle"]
                    and row.get("text_sha256") == digest
                    and row.get("publication_status") == "permitted"
                    and row.get("publication_basis") == "public-domain"
                    and {"cli", "download"} <= set(row.get("surfaces") or ())):
                released.add(digest)
    return frozenset(released)


ADMITTED_LATIN_RELEASES = _admitted_latin_releases()
if ADMITTED_LATIN_RELEASES != {
    "3038efc01f0f7b132cc7d03b53fff17d7d2e7b3a0950dc8e7243295de4b87e12",
}:
    raise AssertionError("reviewed Latin releases of quarantined words changed")
POSTCONC_QUARANTINE_PUBLIC_SHA256 = POSTCONC_QUARANTINE_SHA256 - ADMITTED_LATIN_RELEASES
POSTCONC_QUARANTINE_BASELINE_ROWS = 172
FDLC_TARGET_FIELDS = (
    "mass",
    "form_id",
    "proper",
    "cycle",
    "occurrence",
    "lang",
    "extent",
)
FDLC_QUARANTINE_FIELDS = frozenset(FDLC_TARGET_FIELDS) | {
    "antecedent_calendar",
    "antecedent_mass",
    "antecedent_proper",
    "availability",
    "reason",
    "rights",
    "witness",
    "source_id",
    "witness_artifact_id",
    "verified_on_page",
    "verified_artifact_page",
    "verified_printed_page",
    "verified_heading",
    "verified_url",
    "quarantined_text_sha256",
    "relation",
    "note",
}
FDLC_BODY_FIELDS = {
    "body",
    "content",
    "english",
    "lines",
    "text",
    "texts",
    "translation",
    "translations",
}
FDLC_ARTIFACT_PREFIX = (
    "artifact.federation-of-diocesan-liturgical-commissions."
    "mystagogical-reflections"
)
FDLC_ARTIFACTS = {
    "2012-advent": (
        f"{FDLC_ARTIFACT_PREFIX}.2012-2013-collects.collect-mystogogy-advent"
    ),
    "2012-christmas": (
        f"{FDLC_ARTIFACT_PREFIX}.2012-2013-collects.collect-mystogogy-christmas"
    ),
    "2012-easter": (
        f"{FDLC_ARTIFACT_PREFIX}.2012-2013-collects.collect-mystogogy-easter"
    ),
    "2012-lent": (
        f"{FDLC_ARTIFACT_PREFIX}.2012-2013-collects.collect-mystogogy-lent"
    ),
    "2016-78b": (
        f"{FDLC_ARTIFACT_PREFIX}.2016-collect-and-prayer-after-communion."
        "combo-col-pac-78b-ordinary-trinity-13"
    ),
    "2016-78c": (
        f"{FDLC_ARTIFACT_PREFIX}.2016-collect-and-prayer-after-communion."
        "combo-col-pac-78c-ordinary-14-23"
    ),
    "2016-78d": (
        f"{FDLC_ARTIFACT_PREFIX}.2016-collect-and-prayer-after-communion."
        "combo-col-pac-78d-ordinary-24-30"
    ),
    "2016-78e": (
        f"{FDLC_ARTIFACT_PREFIX}.2016-collect-and-prayer-after-communion."
        "combo-col-pac-78e-ordinary-31-christ-the-king"
    ),
}
FDLC_FIRST_EDITIONS = ("2012-2013-collects", "2016-collect-and-prayer-after-communion")
FDLC_QUARANTINE_NOTE = (
    "An exact approved-English exemplar and locator were recorded, but the "
    "applicable permission is limited to a free non-commercial Internet display. "
    "It does not authorize retention of the wording in this tracked corpus or "
    "its generated and downloadable artifacts. The wording was quarantined and "
    "is represented only by the SHA-256 fingerprint above."
)
# Exact text-free evidence retained when the 40 protected strings were removed.
# Each row is target identity, artifact alias, artifact page, and SHA-256 of the
# exact removed UTF-8 TOML string.  Keeping this fixture independent from the
# inventory makes digest substitution, locator drift, and target loss visible.
FDLC_QUARANTINE_EVIDENCE = {
    (mass, form_id, proper, cycle, int(occurrence), lang, extent): (
        FDLC_ARTIFACTS[artifact],
        int(page),
        digest,
    )
    for line in """
advent-2|main|Collect|all|1|en|body|2012-advent|4|3a3cc9a31c3a563602aba53d3c3dc2dea7a3521c53eca7ee0d8829185680b598
advent-3|main|Collect|all|1|en|body|2012-advent|6|82bc12a767d8ef332f00a2b5726d8812165e0b95342e0e074e8be23e8a7a3d9f
baptism-of-the-lord|main|Collect|all|2|en|body|2012-christmas|6|1d54e88bbd8ec4b9c2e51e0fa087d9dbcce0f263dbe199c93dd9e6935caa3dc7
christ-the-king|main|Collect|all|1|en|body|2016-78e|12|c76f8c27a3f744a22e1388ecf9a275004d41547205613a9864217b5182592274
christ-the-king|main|Prayer after Communion|all|1|en|body|2016-78e|13|0c30639011bc33d7107195911fbf8cafdd03992e96fd0336c305ce06bbe9b4b9
easter-2|main|Collect|all|1|en|body|2012-easter|3|529e4ac3a24ce1000c2d9aaa8b0e707ac46f22a587d7b70863d5831d1368b835
easter-3|main|Collect|all|1|en|body|2012-easter|4|2d8cd9c27de53ab2ee6b8a8168de31f7319821aaeec7163b4fb1ffffd597213e
easter-5|main|Collect|all|1|en|body|2012-easter|6|c6d47f6d8a72ef14b2e849a893fb1d08a2bfa2bd0690285018224d4bf4cea9d3
easter-6|main|Collect|all|1|en|body|2012-easter|7|bc0ab3ec2e22f43137ea3a824b32b5ce6d4971cafb1bde602d9415547b9e3967
easter-sunday|main|Collect|all|1|en|body|2012-easter|2|f20bb14e67f4659fa61c963f9cfe3dc61c8ab0e56201ea487ace1e35bee2cdd9
holy-family|main|Collect|all|1|en|body|2012-christmas|3|5a3c8d5d8d3a29a8b84520f1b44c2f007223acc4a02514f1a355d98e8eea6089
lent-1|main|Collect|all|1|en|body|2012-lent|2|aaaa6738dff4e55f737c78401f2f7ddaf4cb2939658111519f7b43b5e7f54088
lent-2|main|Collect|all|1|en|body|2012-lent|3|e076d945b949ae6671a9b7b35dca973fd36bf915d3a0f4f38e11ee2a83ddd108
lent-3|main|Collect|all|1|en|body|2012-lent|4|e0c6d5e95ba2713da3a0ba016edb792fa4a4c6453957f6e9b4613c69a420f7fd
lent-4|main|Collect|all|1|en|body|2012-lent|5|32126106cc7e3da15c95c22b92faeda61b547c5957eda45e47b36ec4d515f84a
lent-5|main|Collect|all|1|en|body|2012-lent|6|cb61a5efab9b95b1c0f4484e7987b7c2f55ffcfc99e98fce8325623077c2216b
most-holy-trinity|main|Collect|all|1|en|body|2016-78b|4|3fdf6b96f0eb7769b83f8970a55b4477300e35caf1188437ff1ae451a5092f1f
ot-11|main|Collect|all|1|en|body|2016-78b|14|bad1c573fbc23a6c76bf922a79fff554bcaa184e2834d70c6a516e72e825c131
ot-11|main|Prayer after Communion|all|1|en|body|2016-78b|15|6a80adab4158f81ac915d34128e3a062621c446282afb7eefe66582f970dd705
ot-12|main|Prayer after Communion|all|1|en|body|2016-78b|17|20f2af0f053a80c16ea101f9c1b04c116a44487bbcd866dcbbc333b05cc43830
ot-13|main|Collect|all|1|en|body|2016-78b|18|707a2630b39c1b42401d50b77e54a54760008223a47d54ad37401ff37b62f56f
ot-13|main|Prayer after Communion|all|1|en|body|2016-78b|19|c2ad7df085071dcfd683dafe4bb0637297018ba040152fdd1e16cd05e45d1b1f
ot-14|main|Collect|all|1|en|body|2016-78c|4|22315106ecc252fd0bc1f0ff3e07419baf114d6059413cf14199d1d00bb8d22a
ot-16|main|Collect|all|1|en|body|2016-78c|8|1ac52fe553e54761dcbf2758edff43fcec92bc41ce7505278eb7b1dc6e384138
ot-16|main|Prayer after Communion|all|1|en|body|2016-78c|9|ff9214719447dc36a927cb614b0619054224fca77ee65b247987a9ba6e608585
ot-17|main|Collect|all|1|en|body|2016-78c|10|842d78bb905ef6fea4f0fc84d824a7c196879466ce301c6eff3e9d6d6bf44fae
ot-17|main|Prayer after Communion|all|1|en|body|2016-78c|11|2527e9bfd8912d78b41387c2b5b7c44e86b6fcb884abd75db04f3e0b94a337f7
ot-18|main|Collect|all|1|en|body|2016-78c|12|1ae2963cc52aa19f60de1301b787738e75dc94470444fffa9907aa011337469e
ot-20|main|Prayer after Communion|all|1|en|body|2016-78c|17|174fe06198912fac7c6425cfbf7212fda9b47fbf2b73bbb84e60a179cb830179
ot-21|main|Prayer after Communion|all|1|en|body|2016-78c|23|f65c1d4207469fc2f12208efcaab32373cbb2233147be2f70fe59ef51a3ac3de
ot-22|main|Prayer after Communion|all|1|en|body|2016-78c|25|495944fa6ea659fd24b81b21f5311ea4835e1974776e815cdaf3a5844d73b08b
ot-23|main|Collect|all|1|en|body|2016-78c|26|910facf09768ce256dc1edf52fa0a69742d62649e441b698244bb7abdeccf158
ot-23|main|Prayer after Communion|all|1|en|body|2016-78c|27|122991459f3f992e0192c121b9a237d45d275b36ca65ecf0ce13a6e54ef26c9f
ot-25|main|Collect|all|1|en|body|2016-78d|6|dd326076826bef5923f93fd821361dc3914109227628db1060465d2842cefef7
ot-25|main|Prayer after Communion|all|1|en|body|2016-78d|7|9ff20d4c276242b1a77d071c3cab70134ccbb6836cf7fe3a9c61ef854a72ad59
ot-26|main|Prayer after Communion|all|1|en|body|2016-78d|11|2b90ced1b5d3f1205f88f59e4db459aa1470da740922e2bea7efd71c6d79ddcf
ot-27|main|Prayer after Communion|all|1|en|body|2016-78d|13|223a2aa477e78da568560fd666ea3c904946e85bceeac7b23c1d44aa08bcc3de
ot-29|main|Prayer after Communion|all|1|en|body|2016-78d|17|76601c2320ed81ae5e1268a9b5499235d90948babeb0db03fc514b39d947e7ae
ot-32|main|Prayer after Communion|all|1|en|body|2016-78e|9|540dbf0da72757ffa1a275dffb175be7b448ce2b18971044cbef07860ccbe45c
ot-33|main|Prayer after Communion|all|1|en|body|2016-78e|11|b68de0168fceab5c8257953008be17c40e20b442ec7c9619b6672250765250e1
""".strip().splitlines()
    for (
        mass,
        form_id,
        proper,
        cycle,
        occurrence,
        lang,
        extent,
        artifact,
        page,
        digest,
    ) in (line.split("|"),)
}
ELLC_EDITION_ID = (
    "edition.english-language-liturgical-consultation.praying-together.1998"
)
# SHA-256 of NFC/whitespace-normalized ELLC sense lines.  The protected words
# are deliberately not retained in this test or reconstructed at runtime.
ELLC_LINE_SHA256 = frozenset(
    """
01c8576bb1453c9c5ef21d54838b79034f5c22c80f46ac173ee352133fb7243a
03f030bf047ffedecbf58558653a2e1b0b6fb811c1117f6de0aebd5e323bcac9
083652146dae34ca5b195aa1913048da2fe1ac687847babf8de3f6d4b59d1a97
0c07a263fc1d2446098667f41c6021a339f8d48820fbb19eb85753b85f89d15b
0da882ca1f892b826fea3215e51613cf9c99ba58545abb9714a22b693142a9a0
0ee2ad90439a0b3ffc415134884f1dbe85cb4b7d14794f7895e9c0e536fd0c8a
15609d5202d47035d2df8d3ebd4ab8354292a7a055f21e4e8ba0d6c96639d70b
169cd3b056cfd01c4475b2ba117e76701d6fbc35674c78d4ab183738e9b28619
16c9633d625b473e00f577fe01b4881e4e751c26fdd1e17056342cc1f4e295b5
19d533ceae2f85af5616497fd930f3eef65957c5fd2d3eeb250616e9c29a8e43
1bb2bf20cce60df202a8299a17bc1017cebfbdb38d852739d2003fdd4bb06fb1
1cbdcd75155878c48761069b1f4905316a86784bc6cda4f2260fe0cb5f1a3176
1fab3540cce5dbf0fe80678f5d3b04cab06c51eb356e3b6570b2513fccfffa2e
210bf867664809a81ebce2eb54b7f17878e2369a39d4721dd6be9672c7b9c3db
230dfca90dcc2a3e7f390d375b31c2d706219bb350e79424504e52112f4466fb
268f1b109bc80246d53af72b2d7337867b6789650d3d851f9f47f5a5940a1973
292e6b4b89e8ae4f998a474830fa8f40ac99a8731354d1b17517ce1a809633a5
2b8cb9e49938296dafe6fef2416d3e34b98fea35bff590173a2737e7bf2895b7
2c104cb993e62222d7ad33b2fe049a83565e182a3e461d019615ad013c56d8cf
321f1ec52d6d2de96b80ba3b2a0b82f0d353e99920bc092fe07531a1daab8cd0
35e2f8d0a78602f8fad11d3ff34f5e2736cd1367220bef536a498d2fd6e389a8
391914b3dd0d53ee190409dad4dbe3d513d088abaa9b64a28050ea1f21d465c4
3978e47f9c0df68481ec2fa8ebfb88119ee0c722bc80d043d84e0ea4c80bb348
3a0121302ba9091d50c7820ce170d0d50f8ce1f39ca3657ceaae2b98856a7a83
3cbc1625acd32b5bbd9789e496d09f638ef702bd05fab9f58635b9ffe7cc1c5c
3e89a95036799784626761699322a694ac292f4df35ef4af0158660fef079670
422b89d21f191fd3bf4eeab3709c20fa1339269d1b13cfbae5f5002c2933bb68
43b925fa0e8bea56d14cebf00dfc7e6a90f9f5519e2a83653a014cfdc6d44786
4a6b912157b7540cecd9f1233ee15a59403a7c1d0a41765756e5db1ae98ed95e
4c2eefa78d6e8b0eeb4c9ec8d8579ffb79102ee4c5f6206198d5860f14501f71
4d4bdf854bf565bf2f8abedfe4f719221a3a059606cfb4991df894d453803b13
50d6c8175648255e90537274615fcd8759d6060b9ac8cca9ab9b896baef1aeb8
598a3f2a060b3677764de4989685e9fa2a4e530f328b861031faecbf93f62f36
5ef37b6f490465a08d8b56001ed72ea1e07fc0efb953c7b4e461718b32879401
681933bf1150848e72696f5dec7c22477736cad27d93dba0db6e61294dcb1579
6fb6a0ec05abd6f679d50a7912d43e4b36cf3db4ceae9f1440d94ce9a8c56bee
714e05555610ab1741212da737544fbc15dba8cc0780f987a0daeb44c3aa46f2
7451e95233124f8b34667f8a102102d75b72fff0606e1c51fb16da6fce55ca5a
762e148c503f269b71571b77b06cbd2a63f248f3f05c3b580b51c925d579d61f
77872da6c1ddc11c4ab2ed92466a5c599eb6b7867f7460969e299812c07b20aa
7d0c578f2b0363c30c6a0c315052500fb9e4c84f1703f6eb0f5f4bec91c623b8
7dcd528ec68046977e4c41973a5d3b09089e05a7159c0b6d2a2309648235b199
7e314dee770c129782c2261cb79907e02634bd3b7b30e5b12107b77c8410a57d
816119db8bc9e597013dbda43388214d087461c858570a3b01a6ea7262531fa3
8486c21ef8b4987f699479a18f5eca71df85946a09541da8be14cd2f143329c9
870badea56e53193b38c8d3436d80578d8a042b61bbcf072579478ee2385d8dc
871d49844353a78cf911d8ba1040b0b11919985295d5075d2180cea24ca1b234
89254a08cc3c6cd21462218155ed50be616b950c56ef98f735429c8d38a5ed3b
8a1df83877acc69b97b2309cb7e75ee4415a726c8f811d800c90c7150dcede0d
8a66173d2620db274e838e86d57df789f455ffd481f2938746509f6d7feef62e
8d2a01d94b4659e43e134a2b0a691eb0a5522a915a880fbdb0dcd9fe053d4113
8f75047ae8acbd4adbe8a8da380483580e13d3adf99fec2b975b5ecd00cdb082
8fbf71a1a29b2428d801455dc5481f3fcf65fbe7609f38a81c5e6c10dca97a93
90ebd2dea09943d16be912edc9a813a9844ca699d2580491f29dc48954c9c060
90ec20563f0516d20c414c95f9b69a4f2f3fe1bc6a7ac35525ba43e8cb03a41d
944b41406aa367ed8b46a23443e305280a41fc236c10dcbc88da3ff738bb8b15
9510c55f1d5ea3abf05fa04eb5718a436ebdb4930d980bf8038af63a161affb1
959a4087b9a193f46edf9d2926322ab514cfb5ac346469470ff2c69925f5e343
96ad0fb25487a0fe55fc59335e5e2d6c22d56c3671f23327a4d6fc6a6a6636f9
9b3b983d2020dabfee2531a9ef4b4b099b9fc9251b524fbc3a31c66b4d8b71d9
9b847c0eb54f39a47d80867e5cb5ea3a7df1f409ff31cabd52fed3b8d224847d
9c8674277cc17e584d5ec3acfaaf6d4e9afcacda1270d6383663a7e40a4ff3c0
a028c445a731f9164b5dd54e272a44de265abca1c9c4cd092eb34043aabc8f75
a521602157286154e4ac32d36d8b29fa73df3e7a9ef08754512f8dc41ed8c2f3
a5e7db1c649d8b28404113d69b2169b5144bfa3d6f1746b8b62df8ce742951f8
a8f1f246867bc41ac3b36fdbf1befb07a4f86deafb605e6146d1be912bf2fb9a
ac95171c155a4ad58e7306fbafe0bc06497fca2c2f0815322d46a969b1fb0e08
afa5fca21964c9ece808bc3e9ef63a3a1271e7941de132387dbb42e7287c4d47
b050cbe4e0e7a3d7a869c62ff613405f76b49b28da488c469c5ca6e2ed4f187d
b44ec458105366ac38d319396644345510a7cb5269e6de9316d8938e4e1d1353
b4768c8f4ea5aa1fcffabf70e258829547d7f6290d11c375f9efae325a8ceaac
b7b168eead2cde59afffc286d3c61594b37cdc59721bdae30297bd4f6ac6f43c
b95c2e0ca8879fab7a35cdc6714735198e035e8a039cf1cbba22d2ca75ec2ac1
bab0fae6026fb49d07306f6a156a4c6dd3ad2a6776d3aa5113816c91909ceec1
bcdc1808c484acce9c9cd15b221fb3f8f66ffc51b9bec068e50369f719f2ee46
bd224aa28ddfcd496903f984cec724aa74149438ddb65282f6183f20603b2590
c09b5330541b566f7888757dd24c648e76ebe3db7f912edb6ce3a200bc99e179
c4c65632ddd24d76b48ff5b177f4ac2f875ec4123abb0f90b2d5d6de29af61d3
c9b242c5ae3c916ae18b6f837fb643d9bc77df14d80ca5ef902463142676ee1b
cac709eea49356e01117c20503472559a072277bde3255ce743c5cd30ee95fc0
cbe3153c0f2dc60423a7121c533c6fb8fb5e78fe2c6e4fb5e2b14e6032e1cd0e
cc20bbe1f2d08b19aaf57c6ccffdc195be79d3856f711832a59ce27f22157d5f
cce331567035959a480dcc36160d778b0640a27c683d1dcfd52f0fe5181b9264
cf2d6b448119f9c4455e0310b5140a84bc5db3b81d28cff7217955a3e1696436
d0dabd563b8199e1859a3380994d7c06c4602be0828fdeb1e0e99984d35ca7f2
d291c2f8c7d1f4c4d0ebb17a2fa8ff75c6fdc0f06d763d6df9dbc777f9475143
d36c35f9f394b771bbf277c401a1a97e52981932bfdb46b1c5563717e1cb2ce9
d3b28d01b4ca215e0eb270ac3f64088c9d35ce6f3a747c6bee3d0f492d539731
d552cb084629f304f10e8ee41190dc5287e772fdd43f854f8f6a45664e25f898
d6a3f0b0c54a124ecea4910e886951c0e42f1e10adbb38ed169be55f3cc42cca
da0a4456943c711eea4010c00988670c1938b883a4f8bf019813d81b746951a7
da5ca96b71e9e01dd7d320449d7aaf41278a5f734192fc224a946cd5749b9089
db06cd6bd5318cc99750e19d9024f9d3100092993cd4d9a3349d95963da0fb75
dbcb715e16978b183fd24abcd086609e2e68b56f22ae34ccaa21e594370e29d1
dc21de297935cddb8a68c66064d262d4311da38788cb80f8102b83b62624f107
dc79d5279c604001f0c8610db901d549046e026b847149b77424b9728c88ba69
dee132feb1a819d45ead3750097aceb8f5d690917f7b6eaeaa8d21a5637b4223
deb5f56d63598a39581ca754369d076ceef6136bc182095d408212418e8acef0
e2133e2efd5ded2e31b7cf8c6890a52e8e69c80d91fb98806cc873a8343f9692
e39034cdc6c08df427bdef86c19bca5e78daa10e39dc74c0cc84396ccd166691
e582b88aa2550cdd0290b2a1118cfd68eb02126d702ea1c68e3bfc47a1737e1b
e7a8ddec2acfadd31a3b160b3ac0e4bc7640b424616a96c9bfdff2e3204bed0f
e88327f8d488296686cd2a8e564ec55823ab3df874d675c85c26006ae7e50d13
e9c5f9ef82d0caaf8df6122527f59a58674f8eb78681532beb64d224a7e48d86
ebd018bcbad71bf1edf5784123a1bf72170059a4c2e3ee20d4777abdca571348
ec4ab90762a4c52ccddd881c44e94a9965118d22d8291f9514d7c424abe554fb
ec710cf99c90fe1f1c3c7feab570c9483dfd31558179dc66d3b23d5dab2c786a
f70183184c1534a12a8ff32301a3764db206ee8482032024c87f928506ebc4b4
f9cc23f5a35b6e44ede2afbe24ff5e4e4dcab226d3d1262696e83f0c3a1500b3
fdd531594be4cb0422eceb8b5ac6e4269423a51e6eda8e21e78d6e2b2d4a6e0c
""".split()
)
ELLC_BODY_SHA256 = frozenset(
    """
254d4276eb9e8714713822afb9bd4ab4b3578ba8d231e99c5ca6266e39549226
2b6a21e4cd3a16dfc15e26e40dccfea0c5fa1da238e64d8fa959808d3b71af1f
3433a5ed7b29965061f901e0ea7d56f3eae90207ff9f48831630f4e6253b601e
35976eab28f72c97a4aa53953cfb1190b135e9c1782e2845548714f364285218
429d30637371eb4a7c2d24d81dae769dd69c2b2661e6c403f594f4bb41d048fc
4ea684bfdfdc8efe0d35eb417067459c31b63955a0aafc075674c5a84267f313
6018f010a53d224d76a7363f77baaf5c6d2ba8c3e19c519810283553cc1e05fc
60d028d062702e77c6b4f7ee1b4a80f7cd10a86fd8376889f03881af1c764790
a532e104797f6cc1736216db8e17fecef76514eaeb006ed8066aa17d9b9911ba
c865b4de0ffbd0d479520306d8dfdba19e7b59754e833b0159f7759a90e803f6
e31bf7d126222f5932425565dbbef16a8577550db53dad9f63895943f13c60af
""".split()
)
ELLC_TEXT_SHA256 = ELLC_LINE_SHA256 | ELLC_BODY_SHA256
# Word-count plus SHA-256 of case-folded alphanumeric tokens for the two
# protected Collect fragments formerly embedded in source-study notes.
PROTECTED_SNIPPET_FINGERPRINTS = {
    4: {"341a696549ed4123c802379f9cbc18e6209a59e5de1264016e80988aefedea2c"},
    5: {"400474acfe4f785a89407bf6650d46e68261377d0f6d696df5a91b5b885ea692"},
    6: {"e76bbc0b0b6fa98e023bd35384a241cb59f3b1023968218eb80ab05739d532ac"},
    12: {"c17a74c6a3e86d43592c9cfabd2bf3f32f36d0c86fb9b9b57db08ade28fed67c"},
    13: {"9b61b40caf1ecc6c6729e836aa984c9cfa85a1155f9eecfec8ee3f70a93607cb"},
}
# The liturgy generators intentionally have the narrower allow-list documented
# by the publication policy.  The general Sources reader may publish a genuine
# redistribution licence (for example CC BY-SA), but never an unresolved or
# surface-limited permission record.
UNSAFE_LITURGY_RIGHTS = {"licensed", "permission", "unresolved"}
# `qualified-public-domain` is the publication policy's priority-6 basis
# (src/sources/inventories/holy-see-twenty-year-term-rights-v1.toml): public on
# every liturgy surface, but only beside that record's verbatim notice, which
# `tools/public-alpha` and the generators enforce wherever it carries words.
PUBLIC_LITURGY_RIGHTS = {"project-created", "public-domain", _qualified_public_domain.BASIS}
SOURCE_DISTRIBUTABLE_RIGHTS = {
    "licensed", "project-created", "public-domain", _qualified_public_domain.BASIS
}
IDENTITY_FIELDS = {
    "artifact",
    "artifact_id",
    "edition_id",
    "source",
    "source_id",
    "witness",
    "witness_artifact_id",
    "witness_passage_id",
}
RESTRICTED_TRANSLATION_METADATA = IDENTITY_FIELDS | {
    "acknowledgement",
    "byte_size",
    "hash",
    "indexable",
    "license",
    "notice",
    "page",
    "page_count",
    "path",
    "permission",
    "quarantined_text_sha256",
    "rejected_detectors",
    "retrieved",
    "rights",
    "rights_basis",
    "rights_status",
    "sha256",
    "source_url",
    "surfaces",
    "verified_artifact_page",
    "verified_heading",
    "verified_on_page",
    "verified_printed_page",
    "verified_url",
}
SAFE_RESTRICTED_PROJECTION_FIELDS = {"target", "lang", "state"}
SAFE_PROPER_TARGET_FIELDS = {
    "mass",
    "form_id",
    "proper",
    "cycle",
    "occurrence",
    "extent",
}
SAFE_ORDINARY_ABSENCE_FIELDS = {"key", "label", "count", "state", "kind"}
SAFE_ORDINARY_LANGUAGE_ABSENCE_FIELDS = SAFE_ORDINARY_ABSENCE_FIELDS | {"lang"}
SAFE_COMMON_FROM_FIELDS = {"scope", "options"}
SAFE_COMMON_OPTION_FIELDS = {"mass", "form_id", "selection"}
SAFE_COMMON_FROM_SCOPES = {"missal-antiphons"}
LATIN_CAPABILITY_BODY_FIELDS = {
    "body",
    "content",
    "lines",
    "text",
    "texts",
    "translation",
    "translations",
}
LATIN_CAPABILITY_AUDIT_FIELD_PARTS = {
    "artifact",
    "evidence",
    "hash",
    "locus",
    "locator",
    "page",
    "passage",
    "permission",
    "provenance",
    "rights",
    "sha",
    "source",
    "verification",
    "verified",
    "witness",
}
ORDINARY_ABSENCE_KINDS = {
    "model-gap",
    "no-exemplar",
    "not-applicable",
    "outside-layer",
    "rights-unresolved",
    "rights-withheld",
    "witness-gap",
}
NON_NEUTRAL_ABSENCE_KEY_PARTS = (
    "artifact",
    "copyright",
    "ellc",
    "icel",
    "permission",
    "source",
)
SOURCE_INVENTORIES = ROOT / "src" / "sources" / "inventories"
LITURGICAL_ENGLISH_RIGHTS = SOURCE_INVENTORIES / "liturgical-english-rights-v1.toml"
PUBLIC_LITURGY_ROOTS = (
    STRUCTURE_ROOT / "ordinary",
    STRUCTURE_ROOT / "propers",
)
RUBRICS_SOURCE_ROOT = ROOT / "src" / "sources" / "calendars"
RUBRICS_PUBLIC_ROOT = STRUCTURE_ROOT / "rubrics"
# Every missal's Latin publication inventory: once the 1962 Latin was fully
# admitted, the postconciliar inventory's removed bodies became the live
# fail-closed hashes, so the scan reads all of them.
PROPER_LATIN_INVENTORIES = tuple(sorted(
    (ROOT / "src" / "sources" / "inventories").glob("*-proper-latin-provenance-v1.toml")
))
RUBRICS_ALLOWED_LATIN_PATHS = {
    "postconciliar": frozenset(),
    "roman-1962": frozenset(),
    "roman-pre-1955": frozenset(
        {"$.precedence.latin", "$.saturday_office.latin"}
    ),
}
RUBRICS_PRIVATE_PUBLIC_FIELDS = {
    "artifact",
    "artifact_id",
    "derived_from",
    "edition_id",
    "source_id",
    "witness",
    "witness_artifact_id",
    "witnesses",
}
DOWNLOAD_ROOTS = (
    ROOT / "pdf",
    ROOT / "downloads",
    *PUBLIC_LITURGY_ROOTS,
)
HANDOFF_OPAQUE_SUFFIXES = frozenset(
    {
        ".avif",
        ".gif",
        ".jpeg",
        ".jpg",
        ".pdf",
        ".png",
        ".tif",
        ".tiff",
        ".webp",
    }
)


def files_under(*roots: Path) -> list[Path]:
    """Every current payload, including an untracked file a build might copy."""
    return sorted(
        path
        for root in roots
        if root.is_dir()
        for path in root.rglob("*")
        if path.is_file()
    )


def public_text(path: Path) -> str:
    """One browser product as text, unpacked where it is a gzip pack.

    Since 2026-12-12 (95badbddf6, ae175ad49e) nearly every public JSON file is
    a `.json.gz` pack. A scan that still asked for `*.json` found four small
    files and passed without reading the corpus.
    """
    content = path.read_bytes()
    if content[:2] == b"\x1f\x8b":
        content = gzip.decompress(content)
    return content.decode("utf-8")


def public_json(path: Path):
    return json.loads(public_text(path))


def public_liturgy_files(roots: tuple[Path, ...] | None = None) -> list[Path]:
    """Every Ordinary and Propers product, at any depth and in either form."""
    files = files_under(*(PUBLIC_LITURGY_ROOTS if roots is None else roots))
    unread = [path for path in files if not path.name.endswith((".json", ".json.gz"))]
    if unread:
        raise AssertionError(f"public liturgy files of an unscanned kind: {unread[:5]}")
    return files


def public_source_packs(kind: str):
    """Yield each complete Sources pack (`text_packs` or `edition_packs`)."""
    packs = read_json("structure/sources/index.json")[kind]
    prefix = STRUCTURE_ROOT.parent / packs["prefix"]
    paths = sorted(path for path in prefix.iterdir() if path.is_file())
    if len(paths) != packs["buckets"] or any(
        not path.name.endswith(packs["suffix"]) for path in paths
    ):
        raise AssertionError(f"{kind}: the packs on disk are not those of the index")
    for path in paths:
        yield path, public_json(path)


def tracked_files(*pathspecs: str) -> list[Path]:
    """Existing files selected from Git's index, never incidental build output."""
    run = subprocess.run(
        ["git", "ls-files", "-z", "--", *pathspecs],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    return sorted(
        ROOT / item.decode("utf-8")
        for item in run.stdout.split(b"\0")
        if item and (ROOT / item.decode("utf-8")).is_file()
    )


def decoded_text(path: Path) -> str | None:
    """UTF-8 text only; archives, images and other binary evidence stay separate."""
    content = path.read_bytes()
    if b"\0" in content:
        return None
    try:
        return content.decode("utf-8")
    except UnicodeDecodeError:
        return None


@functools.lru_cache(maxsize=4)
def _read_artifact_manifests(works_root: Path) -> tuple[tuple[Path, dict], ...]:
    """Parse every artifact manifest once per run.

    Eleven test methods below ask for the protected artifacts, and each ask
    re-globbed `src/sources/works` and re-parsed all 2,131 manifests: a quarter
    of a second each, three seconds across the class, to read a tree no test
    writes to. The corpus cannot change while the suite runs, so it is read
    once. This is the same thing `test_chronology.py` does with `setUpClass`,
    at module scope because the callers are spread across several classes.

    Treat the records as read-only; they are shared with every later caller.
    """
    return tuple(
        (path, tomllib.loads(path.read_text(encoding="utf-8")))
        for path in sorted(works_root.glob("**/artifact.toml"))
    )


def artifact_manifests(works_root: Path = WORKS_ROOT) -> list[tuple[Path, dict]]:
    """Read the source library instead of maintaining a second protected list."""
    return list(_read_artifact_manifests(works_root))


@functools.lru_cache(maxsize=4)
def _read_segment_records(works_root: Path) -> tuple[tuple[Path, dict], ...]:
    """Parse every segment record once per run; read-only like the manifests."""
    return tuple(
        (path, tomllib.loads(path.read_text(encoding="utf-8")))
        for path in sorted(works_root.glob("**/editions/*/segments/*.toml"))
    )


def segment_records(works_root: Path = WORKS_ROOT) -> list[tuple[Path, dict]]:
    """Segments give an edition evidence through another work's container."""
    return list(_read_segment_records(works_root))


def protected_artifact_manifests(
    works_root: Path = WORKS_ROOT,
) -> list[tuple[Path, dict]]:
    """Artifacts whose manifest records no repository redistribution basis."""
    return [
        (path, record)
        for path, record in artifact_manifests(works_root)
        if record.get("rights_status") not in SOURCE_DISTRIBUTABLE_RIGHTS
    ]


def protected_artifact_identities(
    protected: list[tuple[Path, dict]],
    all_records: list[tuple[Path, dict]] | None = None,
    segments: list[tuple[Path, dict]] | None = None,
) -> set[str]:
    """Artifact ids plus editions for which every artifact is protected.

    A distributable normalized text may sit beside an unresolved capture of its
    permissions page, so one protected sibling must not poison that edition.
    Conversely, a new FDLC-style edition made entirely of unresolved remote
    PDFs is protected even when a projection records only its edition id.

    An edition whose evidence is a segment of another work's container artifact
    owns no artifact of its own, but it is still an edition of its work: it
    counts with its container's rights, so a public-domain constituent edition
    keeps its work from being judged fully protected. A segment whose container
    cannot be found counts as protected. Segments default to the tracked
    library only when the artifact records do too.
    """
    records = all_records or artifact_manifests()
    if segments is None:
        segments = [] if all_records else segment_records()
    artifact_ids = {
        str(record.get("id") or "")
        for _, record in protected
        if str(record.get("id") or "")
    }
    artifacts_by_id = {
        str(record.get("id") or ""): record
        for _, record in records
        if str(record.get("id") or "")
    }
    all_by_edition: dict[str, list[dict]] = defaultdict(list)
    for _, record in records:
        edition_id = str(record.get("edition_id") or "")
        if edition_id:
            all_by_edition[edition_id].append(record)
    for _, segment in segments:
        edition_id = str(segment.get("edition_id") or "")
        if edition_id:
            all_by_edition[edition_id].append(
                artifacts_by_id.get(str(segment.get("artifact_id") or ""), {})
            )
    fully_protected_editions = {
        edition_id
        for edition_id, artifacts in all_by_edition.items()
        if artifacts
        and all(
            artifact.get("rights_status") not in SOURCE_DISTRIBUTABLE_RIGHTS
            for artifact in artifacts
        )
    }
    editions_by_work: dict[str, set[str]] = defaultdict(set)
    owners = [
        *((path.parents[2], record) for path, record in records),
        *((path.parents[1], segment) for path, segment in segments),
    ]
    for edition_dir, record in owners:
        edition_id = str(record.get("edition_id") or "")
        edition_path = edition_dir / "edition.toml"
        if not edition_id or not edition_path.is_file():
            continue
        edition = tomllib.loads(edition_path.read_text(encoding="utf-8"))
        work_id = str(edition.get("work_id") or "")
        if work_id:
            editions_by_work[work_id].add(edition_id)
    fully_protected_works = {
        work_id
        for work_id, editions in editions_by_work.items()
        if editions and editions <= fully_protected_editions
    }
    return artifact_ids | fully_protected_editions | fully_protected_works


def ellc_manifests(
    works_root: Path = WORKS_ROOT,
) -> list[tuple[Path, dict]]:
    return [
        (path, record)
        for path, record in artifact_manifests(works_root)
        if record.get("edition_id") == ELLC_EDITION_ID
    ]


def ellc_identities(records: list[tuple[Path, dict]] | None = None) -> set[str]:
    records = ellc_manifests() if records is None else records
    identities = {ELLC_EDITION_ID}
    identities.update(
        str(record.get("id") or "")
        for _, record in records
        if str(record.get("id") or "")
    )
    for path, _ in records:
        edition_path = path.parents[2] / "edition.toml"
        if edition_path.is_file():
            edition = tomllib.loads(edition_path.read_text(encoding="utf-8"))
            work_id = str(edition.get("work_id") or "")
            if work_id:
                identities.add(work_id)
    return identities


def walk_json(value: object, path: str = "$"):
    """Yield every JSON object with a stable address for useful failures."""
    if isinstance(value, dict):
        yield path, value
        for key, child in value.items():
            yield from walk_json(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_json(child, f"{path}[{index}]")


def walk_strings(value: object, path: str = "$", *, bibliography=None):
    """Yield every string leaf without confusing metadata with object keys."""
    if isinstance(value, dict):
        excluded = bibliography.get(id(value), ()) if bibliography else ()
        for key, child in value.items():
            if key in excluded and isinstance(child, str):
                continue
            yield from walk_strings(child, f"{path}.{key}", bibliography=bibliography)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_strings(child, f"{path}[{index}]", bibliography=bibliography)
    elif isinstance(value, str):
        yield path, value


def string_valued_key_paths(value: object, wanted: str) -> set[str]:
    """Addresses where an exact object key carries a string payload."""
    return {
        f"{address}.{wanted}"
        for address, row in walk_json(value)
        if isinstance(row.get(wanted), str)
    }


def rubric_latin_findings(document: object, calendar: str, label: str) -> list[str]:
    """Permit only the two frozen pre-1955 historical Latin statements."""
    allowed = RUBRICS_ALLOWED_LATIN_PATHS[calendar]
    actual = string_valued_key_paths(document, "latin")
    findings = [
        f"{label} {path}: string-valued latin is not authorized"
        for path in sorted(actual - allowed)
    ]
    findings.extend(
        f"{label} {path}: authorized historical latin statement is absent"
        for path in sorted(allowed - actual)
    )
    return findings


RUBRIC_REPRESENTATIVE_ADDRESS = re.compile(
    r"\$\.orations\.execution\.multiple_lessons\.commemorated_representatives"
    r"\[\d+\]\.slots\[\d+\]\.(?:representative|equivalent)"
)
RUBRIC_REPRESENTATIVE_SOURCE_PREFIX = (
    "passage.triptych.roman-1962-latin-proper-editorial-projection."
)


def public_rubric_findings(
    document: object,
    calendar: str | None,
    protected_identities: set[str],
    label: str,
) -> list[str]:
    """Public rubrics carry structural rules, not protected witness internals."""
    findings = (
        rubric_latin_findings(document, calendar, label)
        if calendar is not None
        else []
    )
    for identity in identities_in(document, protected_identities):
        findings.append(f"{label}: protected witness identity {identity}")
    for address, row in walk_json(document):
        for key, child in row.items():
            normalized = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", str(key))
            normalized = normalized.casefold().replace("-", "_")
            if (key == "source_id" and RUBRIC_REPRESENTATIVE_ADDRESS.fullmatch(address)
                    and isinstance(child, str)
                    and child.startswith(RUBRIC_REPRESENTATIVE_SOURCE_PREFIX)):
                # The Ember Saturday representatives bind each slot to the
                # project's own editorial-projection passage, the identity the
                # public Proper structure already carries for that body.
                continue
            if normalized in RUBRICS_PRIVATE_PUBLIC_FIELDS:
                findings.append(
                    f"{label} {address}.{key}: protected rubric provenance field"
                )
            elif normalized == "edition" and isinstance(child, (dict, list)):
                findings.append(
                    f"{label} {address}.{key}: structured edition internals are public"
                )
    return findings


def normalized_words(value: str) -> str:
    return unicodedata.normalize("NFC", " ".join(value.split()))


class ExtractedHTMLText(HTMLParser):
    """Collect text nodes without treating tags as fingerprint content."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.units: list[str] = []

    def handle_data(self, data: str) -> None:
        self.units.append(data)


def text_units(value: str, path: Path | None = None) -> list[str]:
    """Logical text leaves from rendered and machine-readable public surfaces."""
    units = list(value.splitlines())
    units.extend(line.strip() for line in value.splitlines())
    paragraphs = re.split(r"\n\s*\n", value)
    units.extend(paragraphs)
    units.extend(textwrap.dedent(paragraph).strip() for paragraph in paragraphs)
    suffix = ".json" if (path is not None and path.name.casefold().endswith(".json.gz")) else (path.suffix.casefold() if path is not None else "")
    if suffix in {".json", ".yaml", ".yml"}:
        try:
            document = json.loads(value) if suffix == ".json" else yaml.safe_load(value)
        except (json.JSONDecodeError, yaml.YAMLError):
            document = None
        if document is not None:
            for _, string in walk_strings(document):
                units.append(string)
                units.extend(string.splitlines())
    elif suffix in {".csv", ".tsv"}:
        dialect = "excel-tab" if suffix == ".tsv" else "excel"
        units.extend(cell for row in csv.reader(io.StringIO(value), dialect) for cell in row)
    elif suffix in {".htm", ".html"}:
        parser = ExtractedHTMLText()
        parser.feed(value)
        units.extend(parser.units)
    return list(dict.fromkeys(units))


@functools.lru_cache(maxsize=4)
def postconciliar_quarantine_owner(inventory: Path):
    loader = importlib.machinery.SourceFileLoader(
        "rights_surface_public_alpha", str(ROOT / "tools/public-alpha")
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    module.POSTCONCILIAR_TRANSLATIONS_RELATIVE = inventory
    return module


def postconciliar_quarantine_hash_values(
    inventory: Path = FDLC_INVENTORY,
) -> tuple[str, ...]:
    """Use the validated baseline/active/admission union on every rights surface."""
    owner = postconciliar_quarantine_owner(inventory)
    try:
        return tuple(sorted(owner.postconciliar_quarantined_text_hashes()))
    except owner.ReleaseError as exc:
        raise ValueError(str(exc)) from exc


def postconciliar_quarantine_hashes(
    inventory: Path = FDLC_INVENTORY,
) -> frozenset[str]:
    return frozenset(postconciliar_quarantine_hash_values(inventory))


def unresolved_latin_body_hashes(
    inventories: tuple[Path, ...] = PROPER_LATIN_INVENTORIES,
) -> frozenset[str]:
    """Exact hashes of bodies whose current publication decision is fail-closed."""
    hashes = set()
    for inventory in inventories:
        hashes |= _unresolved_latin_body_hashes(inventory)
    return frozenset(hashes)


def _unresolved_latin_body_hashes(inventory: Path) -> set[str]:
    document = tomllib.loads(inventory.read_text(encoding="utf-8"))
    defaults = document.get("defaults") or {}
    hashes = set()
    for row in document.get("entries") or []:
        if not isinstance(row, dict):
            continue
        publication_status = row.get(
            "publication_status", defaults.get("publication_status")
        )
        if row.get("body_status") != "removed" and publication_status not in {
            "unresolved",
            "withheld",
        }:
            continue
        digest = str(row.get("text_sha256") or "")
        if re.fullmatch(r"[0-9a-f]{64}", digest):
            hashes.add(digest)
    return hashes


def protected_text_findings(
    value: str,
    identities: set[str],
    label: str,
    *,
    path: Path | None = None,
    text_fingerprints: frozenset[str] = ELLC_TEXT_SHA256,
    exact_text_fingerprints: frozenset[str] = frozenset(),
) -> list[str]:
    """Find protected identities and exact ELLC lines without retaining words."""
    findings = [
        f"{label}: protected witness identity {identity}"
        for identity in sorted(identities)
        if identity in value
    ]
    seen = set()
    for unit in text_units(value, path):
        exact_digest = hashlib.sha256(unit.encode("utf-8")).hexdigest()
        if exact_digest in exact_text_fingerprints and exact_digest not in seen:
            seen.add(exact_digest)
            findings.append(
                f"{label}: protected unresolved body sha256 {exact_digest}"
            )
        normalized = normalized_words(unit)
        if not normalized:
            continue
        digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
        if digest in text_fingerprints and digest not in seen:
            seen.add(digest)
            kind = (
                "sense-line"
                if digest in ELLC_LINE_SHA256
                else "body" if digest in ELLC_BODY_SHA256 else "text"
            )
            findings.append(f"{label}: protected ELLC {kind} sha256 {digest}")
    return findings


def archive_protected_findings(
    path: Path,
    identities: set[str],
    *,
    pdftotext: str | None,
    exact_text_fingerprints: frozenset[str] = frozenset(),
) -> list[str]:
    """Stream nested archive members through the same textual/PDF boundary."""
    findings = []
    maximum_member_size = 100 * 1024 * 1024

    def visit(data: bytes, label: str, member_name: str, depth: int) -> None:
        if depth > 4:
            findings.append(f"{label}: nested archive depth exceeds four")
            return
        stream = io.BytesIO(data)
        if zipfile.is_zipfile(stream):
            stream.seek(0)
            try:
                with zipfile.ZipFile(stream) as archive:
                    for info in archive.infolist():
                        if info.is_dir():
                            continue
                        child_label = f"{label}!{info.filename}"
                        if info.file_size > maximum_member_size:
                            findings.append(
                                f"{child_label}: archive member exceeds scan limit"
                            )
                            continue
                        with archive.open(info) as member:
                            visit(
                                member.read(),
                                child_label,
                                info.filename,
                                depth + 1,
                            )
            except (OSError, RuntimeError, zipfile.BadZipFile) as error:
                findings.append(f"{label}: unreadable archive: {error}")
            return

        binary_identities = [
            identity for identity in sorted(identities) if identity.encode() in data
        ]
        for identity in binary_identities:
            findings.append(f"{label}: protected witness identity {identity}")

        suffix = Path(member_name).suffix.casefold()
        if suffix in HANDOFF_OPAQUE_SUFFIXES:
            findings.append(
                f"{label}: opaque binary handoff member {suffix or '<none>'} "
                "is not permitted in a tracked archive"
            )
            if suffix != ".pdf":
                return
            if not pdftotext:
                findings.append(
                    f"{label}: pdftotext is unavailable for the PDF archive member"
                )
                return
            run = subprocess.run(
                [pdftotext, "-", "-"],
                input=data,
                capture_output=True,
                check=False,
            )
            if run.returncode:
                findings.append(f"{label}: pdftotext failed for archive member")
                return
            extracted = run.stdout.decode("utf-8", errors="replace")
            findings.extend(
                protected_text_findings(
                    extracted,
                    identities,
                    label,
                    exact_text_fingerprints=exact_text_fingerprints,
                )
            )
            return

        if b"\0" in data:
            findings.append(f"{label}: undecodable binary handoff member")
            return
        try:
            value = data.decode("utf-8")
        except UnicodeDecodeError:
            findings.append(f"{label}: non-UTF-8 binary handoff member")
            return
        findings.extend(
            protected_text_findings(
                value,
                identities,
                label,
                path=Path(member_name),
                exact_text_fingerprints=exact_text_fingerprints,
            )
        )
        if Path(member_name).suffix.casefold() == ".json":
            try:
                document = json.loads(value)
            except json.JSONDecodeError as error:
                if "/candidate/browse/structure/" in member_name.replace("\\", "/"):
                    findings.append(f"{label}: invalid candidate JSON: {error}")
            else:
                findings.extend(
                    candidate_browse_structure_findings(
                        document,
                        member_name,
                        identities,
                        label,
                    )
                )

    visit(path.read_bytes(), str(repository_relative(path)), path.name, 0)
    return findings


def protected_snippet_findings(value: str, label: str) -> list[str]:
    """Sliding token fingerprints for short protected source-note fragments."""
    tokens = re.findall(r"[^\W_]+", unicodedata.normalize("NFC", value).casefold())
    findings = []
    for width, fingerprints in PROTECTED_SNIPPET_FINGERPRINTS.items():
        for offset in range(0, len(tokens) - width + 1):
            digest = hashlib.sha256(
                " ".join(tokens[offset : offset + width]).encode("utf-8")
            ).hexdigest()
            if digest in fingerprints:
                findings.append(
                    f"{label}: protected source-note fragment sha256 {digest}"
                )
    return findings


# Cannot occur inside a JSON string value, so joining on it cannot create a
# match that spans two of them. The exact re-check below does not rely on that,
# but the separator keeps the pre-filter from being needlessly loose.
_HAYSTACK_SEPARATOR = "\x00"


def identities_in(value: object, identities: set[str], *, bibliography=None) -> list[str]:
    """Which protected identities appear in any string under *value*.

    Asked the obvious way --- for each identity, is it in any of these strings
    --- this is 1,146 identities against roughly 350,000 strings, and it was
    399 million Python-level substring tests and 46 seconds for one call.

    So the strings are joined once and each identity is looked for in the join,
    which is one C-level search per identity instead of one per string. That
    alone would be a slightly different question, because a join can put two
    strings end to end and manufacture a match across the seam; every identity
    the join finds is therefore checked again against the individual strings,
    which is the original question exactly. Nothing is normally found, so the
    exact pass normally does no work at all, and when it does find something it
    reports precisely what the loop reported before.

    The library has since grown to about 19,000 protected identities, so the
    join is searched through `present`, which answers the same membership
    question from the distinct identifier runs.
    """
    strings = [text for _, text in walk_strings(value, bibliography=bibliography)]
    haystack = _HAYSTACK_SEPARATOR.join(strings)
    return [
        identity
        for identity in present(haystack, sorted(identities))
        if any(identity in text for text in strings)
    ]


def without_citations(value: object, bibliography: dict[int, set[str]]) -> object:
    """The same record minus the registered citation fields, keys included."""
    if isinstance(value, dict):
        excluded = bibliography.get(id(value), ())
        return {
            key: without_citations(child, bibliography)
            for key, child in value.items()
            if key not in excluded or not isinstance(child, str)
        }
    if isinstance(value, list):
        return [without_citations(child, bibliography) for child in value]
    return value


def text_without_citations(path: Path, decoded: str, citations) -> str:
    """The text to search for identities. The parsed copy is freed on return."""
    if citations is None or not path.name.lower().endswith((".json", ".json.gz")):
        return decoded
    document = json.loads(decoded)
    registered = citations(path, document)
    if not registered:
        return decoded
    return json.dumps(without_citations(document, registered), ensure_ascii=False)


@functools.lru_cache(maxsize=1)
def missal_bibliography():
    """The release gate's own check of registered Missal citations (b769501160)."""
    return postconciliar_quarantine_owner(FDLC_INVENTORY)._MissalBibliography()


def ordinary_citations(ordinary: dict) -> dict[int, set[str]]:
    """The same check for the Ordinary record that the command line prints."""
    return missal_bibliography().metadata(
        ("structure", "ordinary", f"{ordinary.get('calendar')}.json"), ordinary
    )


def assert_no_findings(
    case: unittest.TestCase, findings: list[str], message: str
) -> None:
    """Report a bounded sample; a corpus-scale leak must not flood test logs."""
    if not findings:
        return
    sample = "\n".join(f"  {one}" for one in findings[:20])
    more = len(findings) - min(20, len(findings))
    if more:
        sample += f"\n  ... and {more} more"
    case.fail(f"{message}: {len(findings)} finding(s)\n{sample}")


def restricted_liturgy_row(row: dict) -> bool:
    """Whether a public row describes a witness withheld on rights grounds."""
    reason = row.get("reason")
    kind = reason.get("kind") if isinstance(reason, dict) else reason
    return (
        row.get("rights") in UNSAFE_LITURGY_RIGHTS
        or row.get("rights_status") in UNSAFE_LITURGY_RIGHTS
        or ICEL_MARKER in str(row.get("source_id") or "")
        or row.get("state") == "rights-restricted"
        or kind == "rights-withheld"
    )


# These are regression fixtures of the already accepted Oct 20/21 source-Git
# decisions, NOT new grants or a production rights registry. The owning
# source-library fingerprints bind complete metadata and byte-parent lineage:
# status, basis, attribution/conditions, CC exclusion, payload hash and extent.
# BSB NoC-NC remains conditional permission, not CC/public-domain clearance.
# Tournai remains a mixed legal exception, including its two non-PD covers.
# Its pin moved on 2026-12-27 (061d698123), which rewrote only the `notes` of the
# parent edition. The artifact record is unchanged since 93410ec2d7, and with the
# former notes put back the fingerprint is again 2163dbbe...
RETAINED_SOURCE_FIXTURES = {
    "artifact.archdiocese-of-toledo.missale-mixtum-mozarabicum.rome-fulgoni-1804.bsb-canvas22-176accd2": [
        "toledo1804",
        "sha256:061cc07ab1e81f30d1d9d4075a6f0dbefb64a39b98feef89dc36f45b5b45ec48"
    ],
    "artifact.archdiocese-of-toledo.missale-mixtum-mozarabicum.rome-fulgoni-1804.bsb-colophon-canvas666": [
        "toledo1804",
        "sha256:e04a808670aaecbb9ea997ac5f8035218b90013b6c6fa0241743c7a7dd5dfefd"
    ],
    "artifact.archdiocese-of-toledo.missale-mixtum-mozarabicum.rome-fulgoni-1804.bsb-editor-canvas667": [
        "toledo1804",
        "sha256:d292f3fcec6277f3235589a80c58ac909e9e0244f84da342355f0fca48725276"
    ],
    "artifact.archdiocese-of-toledo.missale-mixtum-mozarabicum.rome-fulgoni-1804.bsb-title-canvas7": [
        "toledo1804",
        "sha256:70e95f769315e54182c038ce87a97df3f5880a30bfae4276e2cec8411d00f6e8"
    ],
    "artifact.carthusian-order.missale-cartusiense.1627-lyon-pillehotte.bsb-canvas-00007-a28debe6": [
        "carthusian1627",
        "sha256:5e376ee3fdf63e5e825c807d6fd8e04c6afda03da675eb5b7a37e5f538bf4db0"
    ],
    "artifact.carthusian-order.missale-cartusiense.1627-lyon-pillehotte.bsb-canvas-00229-56e46a83": [
        "carthusian1627",
        "sha256:889e8a14cf0eb6cc32a260e50676a41b50fee449d3a155cf78a1c2cd0e51aee3"
    ],
    "artifact.carthusian-order.missale-cartusiense.1627-lyon-pillehotte.bsb-canvas-00230-24435bff": [
        "carthusian1627",
        "sha256:b285b6f3d701918cd99682bc00bffe75cc42e3f772e9e1db76393787215c7772"
    ],
    "artifact.carthusian-order.missale-cartusiense.1627-lyon-pillehotte.bsb-canvas-00231-249f27c4": [
        "carthusian1627",
        "sha256:4fa7238bc41ffd11452ac80007f5e282d62c183dff9cd51660a8f6ea89f1f560"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.bsb-canvas-00001-44b8ddf4": [
        "cistercian1606",
        "sha256:d6d8c84cffca65273fd3d8ce569a0c21fba40b019f58934a1d8a5b9dc3799995"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.bsb-canvas-00027-5ffde528": [
        "cistercian1606",
        "sha256:66584078885caaf7a6cca711b85665a271e900070c3dddcd3abcdeeb25208265"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.bsb-canvas-00028-e9916c53": [
        "cistercian1606",
        "sha256:a11cd96ea476d28c5117d830018420fca575c8a10ddc9a2c9f55fad18e2b4236"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.bsb-canvas-00234-7c8474ea": [
        "cistercian1606",
        "sha256:5a2a3f0bb629c4e5265f9a98e5c594130ca08141fc65b5f812c360e079b7eb55"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.bsb-canvas-00235-2646b0f5": [
        "cistercian1606",
        "sha256:0f2fa1ba07333954521309d36fa32973612e3bb484ed3736dfee2ac24103a1f8"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.canon-facsimile-dc62364f": [
        "cistercian1606",
        "sha256:b627876a66159ed926f783b6c9fef1c8406d7ac3e34acb0871ec7f5ba7d27c8c"
    ],
    "artifact.cistercian-order.missale-cisterciense.paris-marnef-cavellat-1606.post-canon-facsimile-ed5fd115": [
        "cistercian1606",
        "sha256:cddebb89716da2d5b7f5e687b55e3be326fc28f8900d6bd87ce7f4b5ca35fe6b"
    ],
    "artifact.diocese-of-tournai.missale-tornacense.1498-paris-higman-ghent-bhsl-res1379.google-images-1c403b1c": [
        "tournai1498",
        "sha256:fecc61617b05706ce55ca9af9942b39bfceae4757e8d43effe5e9cbcfec863d4"
    ]
}
RETAINED_SOURCE_NOTICE_PINS = {
    "toledo1804": [
        [
            "The Toledo 1500",
            "a1bdf692687ea6e636ca117b77a0c263df799aa57759c01da40b3ae49ab9188c"
        ]
    ],
    "carthusian1627": [
        # Since 2026-12-28 (24c9a414d8) one paragraph covers Pavia 1561 and Lyon
        # 1627. For Lyon it still names canvases 7 and 229-231, the library's
        # NoC-NC condition and the exclusion from CC BY.
        [
            "The Carthusian page images",
            "2c6722acb8504c8794ed8969b8024c36a274ee98f0033c0eb272d7526268e1ed"
        ],
        [
            "Bounded Cistercian, Dominican",
            "e92da49b6ba93e7c1022a5d181182e3141be184b5120f2458f45f37c0614e50b"
        ]
    ],
    "cistercian1606": [
        [
            "Bounded Cistercian, Dominican",
            "e92da49b6ba93e7c1022a5d181182e3141be184b5120f2458f45f37c0614e50b"
        ],
        [
            "Five complete BSB bsb10496382",
            "1df57e6372b40f4a7388f4dfcf502e1c6af3c844d4b96003cb113b45555ab867"
        ]
    ],
    "tournai1498": [
        [
            "The 1498 Tournai missal",
            "0fc175d9c3e79e6c69b6ba777cb2d62573aa9b11c919c76321f88c37917b2716"
        ]
    ]
}
RETAINED_SOURCE_REVIEW_PINS = {
    "source-retention-batch2-2026-10-20.json": "456111896e5beff5bed9b4484b0f3c2500997243d575447d9afbbe5969e5a592",
    "source-retention-batch3-2026-10-20.json": "11ff8a059b8c1a92c3f9e7cbf096c083df8266a91656779e5cad2298ebe769ea",
    "cistercian-1606-post-canon-2026-10-20.json": "7a38e8ff99f0a8ecad429f32727f16aadb8b74d014d041aaf22348e3ab757424",
    "tournai-original-1498-2026-10-21.json": "71c56fc2434af30020542325f4cd7bbb7ef9bc6959cfa6e842574aea4b96a659"
}
RETAINED_SOURCE_REVIEWS = {
    "toledo1804": ("source-retention-batch2-2026-10-20.json",),
    "carthusian1627": ("source-retention-batch2-2026-10-20.json",),
    "cistercian1606": (
        "source-retention-batch2-2026-10-20.json",
        "source-retention-batch3-2026-10-20.json",
        "cistercian-1606-post-canon-2026-10-20.json",
    ),
    "tournai1498": (
        "source-retention-batch3-2026-10-20.json",
        "tournai-original-1498-2026-10-21.json",
    ),
}

# Sources passage authority only: no calendar permission is inferred from the
# dated Gregory ledger row. Common I and Gregory remain distinct targets.
# The three Mame pins moved only with the 2026-10-26 whole-PDF rights_basis
# rationale correction proposed in workflows/reviews/missal-reader-completion-
# 2026-10-26/mame-rights-rationale-correction.json and installed by the accepted
# latin-twelve-admission-adoption.json (8d7e3b301); restoring its
# existing_exact_value reproduces the former 06bc13c6/56cc38a5/2aeeef19 pins.
COMMON_I_SOURCE_PINS = {
    "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.primary-commune-confessoris-pontificis-1-lesson": "sha256:c0e03608eb717ce4b15cdcaf478c3dbdbde83228f3cbcc19e6cf150ace20b656",
    "passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.primary-s-gregorii-thaumaturgi-episcopi-confessoris-lesson-checked-2026-10-20": "sha256:654cdd922b1be53f46814fba3cf6fb3c04ecc655b29b0326b94a84030efa085e",
    "passage.catholic-church.missale-romanum.vatican-typica-1962.primary-commune-confessoris-pontificis-1-lesson-word-collation-2026-10-20": "sha256:8404757635f27d45653a9d75b604fbdd686ea355d4e0ae92318cd3bbbe082b3b",
    "artifact.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.adapted-primary-readings-76d61000": "sha256:113c346c2d5cb9973f0058908f45c8b6c5662f6d574fca043dce28f80c747d41",
    "artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.adapted-primary-readings-la-checked-e3a67098": "sha256:73b8db18243b8ce0fa2442202f4639612183e4288252f83d9dc54ce15876a5e6",
    "artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a": "sha256:11fde86ecd5f8addfdc68c4cb278118f703a47704b35a8e5b415b311400fc070"
}
COMMON_I_PASSAGE, COMMON_I_HISTORICAL_PASSAGE, COMMON_I_TARGET_PASSAGE = (
    list(COMMON_I_SOURCE_PINS)[:3]
)
COMMON_I_CONTROLLER, COMMON_I_HISTORICAL_CONTROLLER, COMMON_I_HISTORICAL_PARENT = (
    list(COMMON_I_SOURCE_PINS)[3:]
)
COMMON_I_TARGET = (
    "artifact.catholic-church.missale-romanum.vatican-typica-1962."
    "cmaa-facsimile-pdf"
)
COMMON_I_READER_BODY_SHA256 = (
    "a22a406e45b16b7acaae009af575f2499d2d111a3036e3d1ac5670d85e9c2d6e"
)


@functools.lru_cache(maxsize=1)
def source_reader_module():
    loader = importlib.machinery.SourceFileLoader(
        "rights_surface_source_reader", str(ROOT / "tools/source-reader")
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


@functools.lru_cache(maxsize=1)
def source_record_paths() -> dict[str, Path]:
    """Use the owning loader, without global validation, bindings or cache writes."""
    owner = source_reader_module().source_library()
    library = owner.Library(ROOT, ROOT / "src/sources", [])
    owner._load_source_records(library)
    if library.errors:
        raise AssertionError("\n".join(library.errors))
    return {key: record.path for key, record in library.records.items()}


def source_evidence_library(identifiers):
    """Fresh bounded graph, using the owner's identities and dependency selectors."""
    owner = source_reader_module().source_library()
    library = owner.Library(ROOT, ROOT / "src/sources", [])
    pending = list(identifiers)
    paths = source_record_paths()
    while pending:
        identifier = pending.pop()
        if identifier in library.records:
            continue
        path = paths[identifier]
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        if data.get("id") != identifier:
            raise ValueError(f"{path}: changed source identity")
        record = owner.Record(path, data["record_type"], identifier, data)
        library.records[identifier] = record
        pending.extend(owner._dependency_ids(record))
        pending.extend(data.get("projected_from") or [])
        pending.extend(data.get("relations") or [])
    return library


def scoped_source_problems(library) -> list[str]:
    """Run owning validators on selected evidence, not a global source acceptance."""
    owner = source_reader_module().source_library()
    library.errors.clear()
    library.payload_paths.clear()
    library.external_payloads.clear()
    # Since 2026-11-02 (84c2f7e041) image bytes live outside Git and the reviewed
    # delivery index binds each one to its manifest path, hash, size and type.
    # Entries for artifacts outside this bounded graph have no owner in it.
    owner._validate_external_deliveries(library)
    library.errors[:] = [
        problem for problem in library.errors
        if "external source payload has no artifact owner: " not in problem
    ]
    # The owner does not open a delivered image. One that is present here must
    # still be the pinned one.
    for path in library.external_payloads:
        local = library.root / path
        if local.is_file():
            record = next(
                one for one in library.records.values() if one.data.get("path") == path
            )
            digest = hashlib.sha256(local.read_bytes()).hexdigest()
            if digest != record.data.get("sha256"):
                library.error(record.path, f"sha256 mismatch for {path}: {digest}")
    for record in library.records.values():
        owner._validate_common_record(library, record.path, record.data)
        owner._validate_strings(library, record)
        owner._validate_record_path(library, record)
    owner._validate_relationships(library)
    owner._validate_artifacts(library)
    owner._validate_passage_locators(library)
    owner._validate_artifact_licenses(library)
    # _validate_artifacts also walks the whole source tree for unowned siblings.
    # Keep every error in this scope; unrelated directories are intentionally
    # absent from this bounded Library and cannot be adjudicated by this check.
    artifact_directories = [
        library.relative(record.path.parent) + "/"
        for record in library.records.values()
        if record.record_type == "artifact"
    ]
    return [
        problem for problem in library.errors
        if not problem.endswith(
            ": artifact payload is not declared by its local artifact manifest"
        )
        or any(problem.startswith(prefix) for prefix in artifact_directories)
    ]


def retained_source_evidence_matches(group: str, root: Path = ROOT) -> bool:
    """Reuse dated local acceptance and outbound exclusions; no current-terms claim."""
    try:
        paragraphs = (root / "THIRD_PARTY.md").read_text(encoding="utf-8").split("\n\n")
        for prefix, digest in RETAINED_SOURCE_NOTICE_PINS[group]:
            matches = [one for one in paragraphs if one.startswith(prefix)]
            if len(matches) != 1 or hashlib.sha256(
                matches[0].encode("utf-8")
            ).hexdigest() != digest:
                return False
        for name in RETAINED_SOURCE_REVIEWS[group]:
            path = root / "src/sources/inventories/eucharistic-research-reviews" / name
            if hashlib.sha256(path.read_bytes()).hexdigest() != RETAINED_SOURCE_REVIEW_PINS[name]:
                return False
    except (OSError, UnicodeError, KeyError):
        return False
    return True


def reviewed_source_git_retention(path: Path, record: dict, *, library=None) -> bool:
    """Exact historical source retention does not confer prose-reader eligibility."""
    fixture = RETAINED_SOURCE_FIXTURES.get(record.get("id"))
    if fixture is None:
        return False
    try:
        group, fingerprint = fixture
        library = library or source_evidence_library([record["id"]])
        held = library.records[record["id"]]
        owner = source_reader_module().source_library()
        return (
            held.path == path
            and held.data == record
            and owner.source_fingerprint(library, held.record_id) == fingerprint
            and retained_source_evidence_matches(group)
            and not scoped_source_problems(library)
        )
    except (OSError, UnicodeError, ValueError, KeyError):
        return False


def common_i_received_words(text: str) -> list[str]:
    """Only the pinned projection's declared accent/ligature/pointing treatment.

    This compares the whole already-identified historical reading; it never
    looks up an identity by normalized text. Retain j and received spellings:
    no i/j, v/u, y/i, ae/e or other undeclared equivalence is introduced.
    """
    value = unicodedata.normalize("NFD", text.casefold())
    value = "".join(one for one in value if not unicodedata.combining(one))
    value = value.replace("æ", "ae").replace("œ", "oe")
    return re.findall(r"[^\W\d_]+", value)


def common_i_verification_only_provenance(
    row: dict, protected_identities: set[str], *, library=None
) -> bool:
    """Prove this exact reader row's controller and independent whole-word chain."""
    if row.get("id") != COMMON_I_PASSAGE:
        return False
    try:
        reader = source_reader_module()
        owner = reader.source_library()
        library = library or source_evidence_library(COMMON_I_SOURCE_PINS)
        for identifier, fingerprint in COMMON_I_SOURCE_PINS.items():
            if owner.source_fingerprint(library, identifier) != fingerprint:
                return False
        passage = library.records[COMMON_I_PASSAGE].data
        historical = library.records[COMMON_I_HISTORICAL_PASSAGE].data
        controller, _ = reader._controller(library, passage)
        antecedent, _ = reader._controller(library, historical)
        if (
            controller["id"] != COMMON_I_CONTROLLER
            or controller["rights_status"] != "project-created"
            or set(controller["projected_from"]) != {
                COMMON_I_HISTORICAL_CONTROLLER, COMMON_I_TARGET
            }
            or antecedent["id"] != COMMON_I_HISTORICAL_CONTROLLER
            or antecedent["rights_status"] != "public-domain"
            or antecedent["derived_from"] != COMMON_I_HISTORICAL_PARENT
            or library.records[COMMON_I_HISTORICAL_PARENT].data["rights_status"] != "public-domain"
            or library.records[COMMON_I_TARGET_PASSAGE].data["artifact_id"] != COMMON_I_TARGET
        ):
            return False
        current = reader.reading_of(library, passage)
        prior = reader.reading_of(library, historical)
        if not current["readable"] or not prior["readable"]:
            return False
        words = common_i_received_words(prior["text"])
        if (
            len(words) != 105
            or common_i_received_words(current["text"]) != words
            or hashlib.sha256(current["text"].encode("utf-8")).hexdigest()
            != COMMON_I_READER_BODY_SHA256
        ):
            return False
        # Reuse the real reader's corpus selectors and output metadata, without
        # invoking its structure writer or inventing a Common I calendar binding.
        work = next(one for one in reader.corpus(library) if one["id"] == row.get("work_id"))
        edition = next(one for one in work["editions"] if one["id"] == passage["edition_id"])
        expected = {
            "id": passage["id"],
            "locus": passage["locus"],
            "source": current["source"],
            "language": edition["language"],
            "text": current["text"],
            "artifact_id": current["artifact_id"],
            "artifact_type": current["artifact_type"],
            "rights": current["rights"],
            "rights_basis": current["rights_basis"],
            "edition_id": edition["id"],
            "edition_path": (
                f"{reader.STRUCTURE_RELATIVE.as_posix()}/"
                f"{edition['directory']}{edition['file']}"
            ),
            "work_id": work["id"],
        }
        return (
            row == expected
            and COMMON_I_TARGET in identities_in(row["locus"], protected_identities)
            and not identities_in(
                {key: value for key, value in row.items() if key != "locus"},
                protected_identities,
            )
            and not protected_text_findings(row["text"], protected_identities, "Common I")
            and not scoped_source_problems(library)
        )
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, StopIteration):
        return False

def source_artifact_findings(path: Path, record: dict, *, library=None) -> list[str]:
    """Separate exact reviewed source-Git retention from prose publication."""
    retained = record.get("id") in RETAINED_SOURCE_FIXTURES
    if retained and reviewed_source_git_retention(path, record, library=library):
        return []
    if not retained and record.get("rights_status") in SOURCE_DISTRIBUTABLE_RIGHTS:
        return []
    label = str(path)
    findings = []
    # One exact grant is reviewed (noncommercial-permissions-v1.json, 3c92df7f98 of
    # 2026-11-08): Pearse and Hooker, Origen on Ezekiel. `allowed` compares the
    # artifact id, the whole record and the payload with that grant. Only the
    # granted file itself is then expected beside the manifest.
    granted = None
    if _reviewed_permissions.allowed(ROOT, record):
        granted = ROOT / record["path"]
        if granted.parent != path.parent:
            granted = None
    # `unavailable` (guidance/sources.md, storage classes) records bytes that
    # could not be obtained, so like the other two it can hold none here.
    if granted is None and record.get("storage") not in {
        "remote", "restricted", "unavailable"
    }:
        findings.append(
            f"{label}: protected artifact storage is not remote or restricted"
        )
    if granted is None and str(record.get("path") or "").strip():
        findings.append(f"{label}: protected artifact declares a payload path")
    for sibling in sorted(path.parent.rglob("*") if path.parent.is_dir() else []):
        if sibling == granted:
            continue
        if sibling.is_file() and sibling != path and sibling.suffix != ".toml":
            findings.append(
                f"{label}: protected artifact retains {sibling.relative_to(path.parent)}"
            )
    return findings


_IDENTITY_RUN = re.compile(r"[A-Za-z0-9._:@+-]+")


def names_other_records(
    value: object, identity: str, registered: frozenset[str]
) -> bool:
    """Whether *identity* occurs only as the start of a longer, registered id.

    `work.x.missale-parisiense` is restricted and `work.x.missale-parisiense-1738`
    is another work. Any run that is not itself a registered id still counts.
    """
    return all(
        run.rstrip(".:") in registered
        for _, text in walk_strings(value)
        for run in _IDENTITY_RUN.findall(text)
        if identity in run
    )


def source_inventory_findings(
    document: object,
    protected_identities: set[str],
    label: str,
    *,
    library=None,
    registered: frozenset[str] = frozenset(),
) -> list[str]:
    """Reject protected words/controllers, not independently proved target testimony.

    *registered* holds the ids of unprotected records, if the caller has them.
    """
    findings = []
    for address, row in walk_json(document):
        payload = [
            row.get(key)
            for key in ("body", "content", "english", "lines", "text", "translation")
            if row.get(key) not in (None, "", [], {})
        ]
        if not payload:
            continue
        # Rights-policy prose and exact acknowledgements are text-free in the
        # relevant sense: they describe a basis but do not offer a liturgical
        # or source passage.  Actual corpus rows identify their language or a
        # liturgical target.
        if not (
            row.get("lang")
            or row.get("language")
            or set(row) & {"element", "element_key", "mass", "proper"}
        ):
            continue
        if (
            row.get("rights") not in (None, *SOURCE_DISTRIBUTABLE_RIGHTS)
            or row.get("rights_status")
            not in (None, *SOURCE_DISTRIBUTABLE_RIGHTS)
            or (
                any(
                    not names_other_records(row, identity, registered)
                    for identity in identities_in(row, protected_identities)
                )
                and not common_i_verification_only_provenance(
                    row, protected_identities, library=library
                )
            )
        ):
            findings.append(f"{label} {address}: protected text is embedded")
    return findings


def restricted_projection_findings(row: dict, label: str) -> list[str]:
    """The public absence is a target and state, never a provenance record."""
    findings = []
    ordinary_absence = ".absences[" in label
    language_absence = ".language_absences[" in label
    if ordinary_absence or language_absence:
        safe_fields = (
            SAFE_ORDINARY_LANGUAGE_ABSENCE_FIELDS
            if language_absence
            else SAFE_ORDINARY_ABSENCE_FIELDS
        )
        unexpected = sorted(set(row) ^ safe_fields)
        if unexpected:
            findings.append(
                f"{label}: Ordinary absence does not have exact safe fields; "
                f"difference {', '.join(unexpected)}"
            )
            return findings
        kind = str(row.get("kind") or "")
        expected_state = {
            "rights-unresolved": "unresolved",
            "rights-withheld": "rights-restricted",
        }.get(kind, "unavailable")
        if row.get("state") != expected_state:
            findings.append(
                f"{label}: Ordinary absence state must be {expected_state} for {kind}"
            )
        key = str(row.get("key") or "").casefold()
        if (
            not re.fullmatch(r"[a-z][a-z0-9-]*", key)
            or any(part in key for part in NON_NEUTRAL_ABSENCE_KEY_PARTS)
        ):
            findings.append(f"{label}: Ordinary absence key is not neutral")
        reader_label = row.get("label")
        if (
            not isinstance(reader_label, str)
            or not reader_label.strip()
            or len(reader_label) > 120
            or "\n" in reader_label
            or "http://" in reader_label.casefold()
            or "https://" in reader_label.casefold()
            or re.search(r"\b(?:icel|permission|copyright)\b|(?:src/|artifact\.)",
                         reader_label, re.IGNORECASE)
        ):
            findings.append(f"{label}: Ordinary absence reader label is not concise public prose")
        if (
            not isinstance(row.get("count"), int)
            or isinstance(row.get("count"), bool)
            or int(row["count"]) < 0
        ):
            findings.append(f"{label}: Ordinary absence count is not nonnegative")
        if kind not in ORDINARY_ABSENCE_KINDS:
            findings.append(f"{label}: Ordinary absence kind is outside safe taxonomy")
        if language_absence and (
            not isinstance(row.get("lang"), str) or not row["lang"].strip()
        ):
            findings.append(
                f"{label}: Ordinary language absence has no nonempty language"
            )
        return findings
    if row.get("state") == "rights-restricted":
        unexpected = sorted(set(row) ^ SAFE_RESTRICTED_PROJECTION_FIELDS)
        if unexpected:
            findings.append(
                f"{label}: restricted state differs from exact safe fields by "
                f"{', '.join(unexpected)}"
            )
        target = row.get("target")
        if isinstance(target, dict):
            difference = sorted(set(target) ^ SAFE_PROPER_TARGET_FIELDS)
            if difference:
                findings.append(
                    f"{label}: restricted target differs from exact safe fields by "
                    f"{', '.join(difference)}"
                )
            if not all(
                isinstance(target.get(key), str) and bool(target[key].strip())
                for key in ("mass", "form_id", "proper", "cycle", "extent")
            ):
                findings.append(f"{label}: restricted target has an empty identity")
            if (
                not isinstance(target.get("occurrence"), int)
                or isinstance(target.get("occurrence"), bool)
                or target["occurrence"] < 1
            ):
                findings.append(f"{label}: restricted target has invalid occurrence")
        elif not isinstance(target, str) or not target.strip():
            findings.append(f"{label}: restricted target is not a safe identity")
        if not isinstance(row.get("lang"), str) or not row["lang"].strip():
            findings.append(f"{label}: restricted language is not a nonempty string")
    if row.get("kind") == "rights-withheld":
        unexpected = sorted(set(row) - {"kind"})
        if unexpected:
            findings.append(
                f"{label}: rights-withheld reason leaks {', '.join(unexpected)}"
            )
    return findings


def common_from_findings(value: object, label: str) -> list[str]:
    """A public Common direction is not its source-study locator."""
    if not isinstance(value, dict):
        return [f"{label}: public common_from is not an object"]
    findings = []
    unexpected = sorted(set(value) ^ SAFE_COMMON_FROM_FIELDS)
    if unexpected:
        findings.append(
            f"{label}: public common_from fields differ by {', '.join(unexpected)}"
        )
    scope = value.get("scope")
    if scope not in SAFE_COMMON_FROM_SCOPES:
        findings.append(
            f"{label}: public common_from scope must be one of "
            f"{sorted(SAFE_COMMON_FROM_SCOPES)}, got {scope!r}"
        )
    options = value.get("options")
    if not isinstance(options, list) or not options:
        findings.append(f"{label}: public common_from has no options")
        return findings
    for index, option in enumerate(options):
        option_label = f"{label}.options[{index}]"
        if not isinstance(option, dict):
            findings.append(f"{option_label}: Common option is not an object")
            continue
        private = sorted(set(option) - SAFE_COMMON_OPTION_FIELDS)
        if private:
            findings.append(
                f"{option_label}: Common option leaks {', '.join(private)}"
            )
        if not isinstance(option.get("mass"), str) or not option["mass"]:
            findings.append(f"{option_label}: Common option has no mass")
    return findings


def latin_capability_findings(value: object, label: str) -> list[str]:
    """A withheld Latin capability is semantic state, never source evidence."""
    if not isinstance(value, dict):
        return [f"{label}: withheld Latin capability is not an object"]
    findings = []
    if value.get("held") is not False:
        findings.append(f"{label}: withheld Latin capability must have held=false")
    for address, row in walk_json(value):
        for key, child in row.items():
            tokens = set(re.split(r"[^a-z0-9]+", str(key).casefold()))
            is_typed_incipit = address == "$.incipit" and key == "text"
            if (
                key in LATIN_CAPABILITY_BODY_FIELDS
                and not is_typed_incipit
                and child not in (
                None,
                "",
                [],
                {},
                )
            ):
                findings.append(f"{label} {address}.{key}: Latin body is exposed")
            if tokens & LATIN_CAPABILITY_AUDIT_FIELD_PARTS:
                findings.append(
                    f"{label} {address}.{key}: Latin audit metadata is exposed"
                )
    return findings


def public_liturgy_findings(
    document: object,
    protected_identities: set[str],
    ellc_ids: set[str],
    label: str,
    source_study_bodies: dict[str, str] | None = None,
    *,
    strict_absences: bool = True,
    bibliography: dict[int, set[str]] | None = None,
    quarantined_text_fingerprints: frozenset[str] | None = None,
) -> list[str]:
    """One machine-readable boundary shared by browser, CLI and downloads."""
    findings = []
    fingerprints = (
        postconciliar_quarantine_hashes()
        if quarantined_text_fingerprints is None
        else quarantined_text_fingerprints
    )
    seen_hashes: set[str] = set()
    for address, string in walk_strings(document):
        digest = hashlib.sha256(string.encode("utf-8")).hexdigest()
        if digest in fingerprints and digest not in seen_hashes:
            seen_hashes.add(digest)
            findings.append(
                f"{label} {address}: quarantined English body sha256 {digest}"
            )
    for identity in identities_in(document, protected_identities | ellc_ids, bibliography=bibliography):
        findings.append(f"{label}: protected witness identity {identity}")
    for address, row in walk_json(document):
        # This mapping is derived from the original objects and their registered
        # owners. Unknown fields and all body hashes still receive the full scan.
        if bibliography and id(row) in bibliography:
            fields = bibliography[id(row)]
            row = {key: child for key, child in row.items()
                   if key not in fields or not isinstance(child, str)}
        if row.get("common_from") is not None:
            findings.extend(
                common_from_findings(row["common_from"], f"{label} {address}.common_from")
            )
        rights = row.get("rights")
        rights_status = row.get("rights_status")
        if rights is not None and rights not in PUBLIC_LITURGY_RIGHTS:
            findings.append(f"{label} {address}: rights={rights}")
        if rights_status is not None and rights_status not in PUBLIC_LITURGY_RIGHTS:
            findings.append(f"{label} {address}: rights_status={rights_status}")
        if (
            rights is not None
            and rights_status is not None
            and rights != rights_status
        ):
            findings.append(
                f"{label} {address}: rights and rights_status disagree"
            )
        if restricted_liturgy_row(row):
            leaked = sorted(set(row) & RESTRICTED_TRANSLATION_METADATA)
            if leaked:
                findings.append(
                    f"{label} {address}: restricted metadata {', '.join(leaked)}"
                )
        if (
            strict_absences
            or ".absences[" not in address
            or restricted_liturgy_row(row)
        ):
            findings.extend(restricted_projection_findings(row, f"{label} {address}"))
    if source_study_bodies:
        rendered = [normalized_words(text) for _, text in walk_strings(document)]
        for element, body in source_study_bodies.items():
            normalized = normalized_words(body)
            if len(normalized) >= 80 and any(normalized in text for text in rendered):
                findings.append(
                    f"{label}: ELLC source-study body {element} is assembled"
                )
    return findings


def candidate_browse_structure_findings(
    document: object,
    member_name: str,
    protected_identities: set[str],
    label: str,
) -> list[str]:
    """Apply today's public schemas to old, downloadable browser candidates."""
    normalized = member_name.replace("\\", "/")
    match = re.search(
        r"(?:^|/)candidate/browse/structure/(ordinary|propers|rubrics)/([^/]+)\.json$",
        normalized,
    )
    if match is None:
        return []
    layer, filename = match.groups()
    if layer in {"ordinary", "propers"}:
        return public_liturgy_findings(
            document,
            protected_identities,
            set(),
            label,
            strict_absences=layer != "ordinary",
        )

    calendar = filename.removesuffix(".json")
    if calendar == "index":
        calendar_name = None
    elif calendar in RUBRICS_ALLOWED_LATIN_PATHS:
        calendar_name = calendar
    else:
        calendar_name = None
    findings = public_rubric_findings(
        document,
        calendar_name,
        protected_identities,
        label,
    )
    if calendar_name is None and calendar != "index":
        findings.extend(
            f"{label} {path}: unknown-calendar rubric exposes string-valued latin"
            for path in sorted(string_valued_key_paths(document, "latin"))
        )
    return findings


def protected_digests(records: list[tuple[Path, dict]]) -> dict[str, str]:
    return {
        str(record["sha256"]): str(path)
        for path, record in records
        if re.fullmatch(r"[0-9a-f]{64}", str(record.get("sha256") or ""))
    }


PDF_TEXT_CACHE = ROOT / "build" / "pdf-text-cache"


def extracted_pdf_text(pdftotext: str, path: Path, digest: str) -> tuple[int, bytes]:
    """`pdftotext` over one PDF, remembered by the PDF's own sha256.

    The rights gate below scans every published PDF --- 210 of them, a quarter
    of a gigabyte --- and extracting their text was twenty seconds, the slowest
    single test in the suite. The bytes are already hashed here to compare
    against protected artifacts, so that hash is the cache key: an entry can
    only be read back for a file with exactly the content that produced it, and
    a changed PDF has a different name rather than a stale entry.

    Only a successful extraction is stored. A `pdftotext` that failed must fail
    again next time rather than be remembered as an empty scan, which would be
    a rights gate reporting that it read a PDF it did not read.
    """
    # The extractor is part of the identity: a different or upgraded
    # `pdftotext` produces different text from the same bytes, and an entry
    # that named only the PDF would serve the old extraction.
    extractor = code_fingerprint(pdftotext)
    entry = PDF_TEXT_CACHE / digest[:2] / f"{digest}-{extractor}.txt"
    try:
        return 0, entry.read_bytes()
    except OSError:
        pass
    run = subprocess.run([pdftotext, str(path), "-"], capture_output=True, check=False)
    if run.returncode == 0:
        try:
            entry.parent.mkdir(parents=True, exist_ok=True)
            aside = entry.with_suffix(f".{os.getpid()}.tmp")
            aside.write_bytes(run.stdout)
            os.replace(aside, entry)
            prune_cache(PDF_TEXT_CACHE, keep=512, pattern="**/*.txt")
        except OSError:
            pass
    return run.returncode, run.stdout


def download_findings(
    paths: list[Path],
    digests: dict[str, str],
    identities: set[str],
    *,
    text_fingerprints: frozenset[str] = frozenset(),
    exact_text_fingerprints: frozenset[str] | None = None,
    pdftotext: str | None = None,
    citations=None,
) -> list[str]:
    """`citations(path, document)` names registered citation fields, if any.

    They are left out of the identity search only. Every string, theirs
    included, is still compared with the quarantined wording.
    """
    findings = []
    text_suffixes = {".csv", ".html", ".json", ".tsv", ".txt", ".yaml", ".yml"}
    # Derived once for the whole sweep rather than per file; see _scanning.
    ordered_identities = sorted(identities)
    identity_markers = markers_for(ordered_identities)
    exact_fingerprints = (
        postconciliar_quarantine_hashes()
        if exact_text_fingerprints is None
        else exact_text_fingerprints
    )
    for path in paths:
        if not path.is_file():
            continue
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if digest in digests:
            findings.append(f"{path}: duplicates protected artifact {digests[digest]}")
        if path.suffix.lower() in text_suffixes or path.name.lower().endswith(".json.gz"):
            raw_text = content
            if path.name.lower().endswith(".json.gz") and content[:2] == b"\x1f\x8b":
                raw_text = gzip.decompress(content)
            decoded = raw_text.decode("utf-8", errors="replace")
            named = present(
                text_without_citations(path, decoded, citations),
                ordered_identities,
                identity_markers,
            )
            for identity in named:
                findings.append(f"{path}: exposes protected identity {identity}")
            findings.extend(
                protected_text_findings(
                    decoded,
                    set(),
                    str(path),
                    path=path,
                    text_fingerprints=text_fingerprints,
                    exact_text_fingerprints=exact_fingerprints,
                )
            )
        elif path.suffix.lower() == ".pdf" and pdftotext:
            returncode, stdout = extracted_pdf_text(pdftotext, path, digest)
            run = subprocess.CompletedProcess(
                args=[pdftotext, str(path), "-"], returncode=returncode, stdout=stdout
            )
            if run.returncode:
                findings.append(f"{path}: pdftotext failed; PDF content was not scanned")
                continue
            extracted = run.stdout.decode("utf-8", errors="replace")
            findings.extend(
                protected_text_findings(
                    extracted,
                    set(),
                    str(path),
                    path=Path(f"{path}.txt"),
                    text_fingerprints=text_fingerprints,
                    exact_text_fingerprints=exact_fingerprints,
                )
            )
    return findings


def ellc_source_rows(
    records: list[tuple[Path, dict]] | None = None,
) -> tuple[Path, dict, list[dict]] | None:
    """The optional, tracked ELLC source-study transcription and its lines."""
    records = ellc_manifests() if records is None else records
    for manifest, record in records:
        if record.get("artifact_type") != "normalized-text":
            continue
        relative = str(record.get("path") or "")
        if not relative:
            continue
        payload = ROOT / relative
        if not payload.is_file():
            continue
        with payload.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        return manifest, record, rows
    return None


def ellc_source_study_findings(record: dict, rows: list[dict]) -> list[str]:
    """Keep the ELLC exception visibly scholarly, exact and line-aware."""
    findings = []
    notice = str(record.get("acknowledgement") or record.get("rights_basis") or "")
    if not (
        "English Language Liturgical Consultation (ELLC)" in notice
        and "used by permission" in notice
        and "www.englishtexts.org" in notice
    ):
        findings.append("ELLC source-study notice is missing or inexact")
    caution = str(record.get("caution") or record.get("notes") or "").casefold()
    if not (
        "not a liturgical book" in caution
        and ("not approved" in caution or "nothing here may be used for recitation" in caution)
    ):
        findings.append("ELLC source-study payload lacks a non-recitation label")
    by_element: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_element[str(row.get("element_key") or "")].append(row)
    if not by_element or any(not key for key in by_element):
        findings.append("ELLC source-study payload has no typed elements")
    if not any(len(element_rows) > 1 for element_rows in by_element.values()):
        findings.append("ELLC source-study payload flattened every sense line")
    for element, element_rows in by_element.items():
        numbers = [str(row.get("line") or "") for row in element_rows]
        if any(not number.isdigit() for number in numbers):
            findings.append(f"ELLC source-study element {element} has an untyped line")
        if any(not str(row.get("text") or "").strip() for row in element_rows):
            findings.append(f"ELLC source-study element {element} has an empty line")
        numeric = [int(number) for number in numbers if number.isdigit()]
        if numeric != sorted(numeric) or len(numeric) != len(set(numeric)):
            findings.append(f"ELLC source-study element {element} reorders sense lines")
    return findings


def ellc_bodies(rows: list[dict]) -> dict[str, str]:
    grouped: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        grouped[str(row.get("element_key") or "")].append(str(row.get("text") or ""))
    return {key: "\n".join(lines) for key, lines in grouped.items() if key}


def ellc_output_findings(
    output: str, identities: set[str], bodies: dict[str, str], label: str
) -> list[str]:
    findings = [
        f"{label}: ELLC witness identity {identity}"
        for identity in sorted(identities)
        if identity in output
    ]
    if (
        "English Language Liturgical Consultation" in output
        or "(ELLC)" in output
    ):
        findings.append(f"{label}: ELLC witness metadata is rendered")
    normalized_output = normalized_words(output)
    for element, body in bodies.items():
        normalized = normalized_words(body)
        if len(normalized) >= 80 and normalized in normalized_output:
            findings.append(f"{label}: ELLC source-study body {element} is rendered")
        for line_index, line in enumerate(body.splitlines(), 1):
            normalized_line = normalized_words(line)
            if len(normalized_line) >= 20 and normalized_line in normalized_output:
                findings.append(
                    f"{label}: ELLC source-study sense line "
                    f"{element}/{line_index} is rendered"
                )
    return findings


# Where a quarantined text came from. A place that has since received lawful
# English may name none of these as the source of its words.
QUARANTINED_ENGLISH_MARKERS = (
    ICEL_MARKER,
    "icel-antiphonary",
    "federation-of-diocesan-liturgical-commissions",
    "fdlc-mystagogy",
    "australian-liturgy-us-emissal",
    "liturgies-net",
)


def ledger_target(row: dict) -> tuple:
    """The place in the Missal that one ledger row is about."""
    return (
        row.get("mass"),
        row.get("form_id", "main"),
        row.get("proper"),
        row.get("cycle", "all"),
        row.get("occurrence", 1),
    )


def quarantine_baseline_rows(document: dict, target: tuple) -> list[dict]:
    """The conserved record of what was removed there; it outlives the open row."""
    return [
        row
        for row in document["english_quarantine"]["baseline"]
        if ledger_target(row) == target and row.get("lang") == "en"
    ]


def english_entries(document: dict, target: tuple) -> list[tuple[dict, dict]]:
    return [
        (entry, translation)
        for entry in document.get("entries") or []
        if ledger_target(entry) == target
        for translation in entry.get("translations") or []
        if translation.get("lang") == "en"
    ]


def text_digests(text: str) -> set[str]:
    return {
        hashlib.sha256(value.encode("utf-8")).hexdigest()
        for value in (text, normalized_words(text))
    }


def lawful_replacement_findings(
    document: dict, target: tuple, *, quarantined: frozenset[str] | None = None
) -> list[str]:
    """English now standing where a text was quarantined must have its own basis.

    It is not the removed text, it names none of the removed text's sources, and
    it is either a registered public-domain printing or project English made from
    a named Latin witness. Findings name the place, never the words.
    """
    label = "|".join(map(str, target))
    if quarantined is None:
        quarantined = postconciliar_quarantine_hashes() | POSTCONC_QUARANTINE_SHA256
    entries = english_entries(document, target)
    if len(entries) != 1:
        return [f"{label}: {len(entries)} English entries where one was expected"]
    entry, translation = entries[0]
    findings = []
    text = str(translation.get("text") or "")
    if not text.strip():
        findings.append(f"{label}: the English entry is empty")
    if text_digests(text) & quarantined:
        findings.append(f"{label}: the quarantined English is back")
    provenance = json.dumps(
        [
            {key: value for key, value in entry.items() if key != "translations"},
            {key: value for key, value in translation.items() if key != "text"},
        ],
        ensure_ascii=False,
    ).casefold()
    findings.extend(
        f"{label}: names the quarantined source {marker}"
        for marker in QUARANTINED_ENGLISH_MARKERS
        if marker in provenance
    )
    paths = source_record_paths()

    def source(identifier: object) -> dict:
        path = paths.get(str(identifier or ""))
        return tomllib.loads(path.read_text(encoding="utf-8")) if path else {}

    rights = translation.get("rights")
    if rights == "public-domain":
        artifact = source(entry.get("publication_artifact_id"))
        passage = source(entry.get("publication_passage_id"))
        if artifact.get("rights_status") != "public-domain":
            findings.append(f"{label}: its printing is not a public-domain artifact")
        if (
            not artifact.get("sha256")
            or artifact["sha256"] != entry.get("publication_artifact_sha256")
        ):
            findings.append(f"{label}: its printing is not the pinned one")
        if not artifact or passage.get("artifact_id") != artifact.get("id"):
            findings.append(f"{label}: its passage is not in the named printing")
    elif rights == "project-created":
        latin = [
            entry[field]
            for field in ("source_latin_passage_id", "ancient_passage_id")
            if entry.get(field)
        ]
        if not latin or not all(source(one) for one in latin):
            findings.append(f"{label}: study English names no registered Latin source")
        if entry.get("source_latin_passage_id"):
            controller = source(
                source(entry["source_latin_passage_id"]).get("artifact_id")
            )
            if controller.get("rights_status") not in SOURCE_DISTRIBUTABLE_RIGHTS:
                findings.append(f"{label}: its Latin has no publication basis")
    else:
        findings.append(f"{label}: rights {rights!r} do not clear this English")
    return findings


@functools.lru_cache(maxsize=1)
def fdlc_public_editions() -> dict[str, tuple[str, dict]]:
    """Every public FDLC edition record, by edition id, from the edition packs."""
    return {
        document["edition"]["id"]: (path, document)
        for _, pack in public_source_packs("edition_packs")
        for path, document in pack.items()
        if path.startswith(FDLC_PUBLIC_PREFIX)
    }


class TrackedSourceBoundary(unittest.TestCase):
    def test_english_rights_record_does_not_seek_a_redundant_web_grant(self) -> None:
        document = tomllib.loads(LITURGICAL_ENGLISH_RIGHTS.read_text(encoding="utf-8"))
        section = document.get("seeking_a_licence") or {}
        self.assertIn("standing permission is the grant", section.get("answer", ""))
        self.assertNotIn("A written grant from ICEL", section.get("answer", ""))
        self.assertIn(
            "global-computer-networks",
            " ".join(section.get("source_ids") or []),
        )

    def test_postconciliar_quarantine_hashes_are_derived_fail_closed(self) -> None:
        values = postconciliar_quarantine_hash_values()
        self.assertGreaterEqual(len(values), POSTCONC_QUARANTINE_BASELINE_ROWS)
        self.assertEqual(postconciliar_quarantine_hashes(), frozenset(values))

    def test_manifest_protected_sources_track_metadata_not_payloads(self) -> None:
        """Uncleared sources stay remote/text-free; exact retained evidence is separate."""
        protected = protected_artifact_manifests()
        self.assertTrue(protected, "the source library declares no protected artifacts")
        failures = [
            finding
            for path, record in protected
            for finding in source_artifact_findings(path, record)
        ]
        assert_no_findings(
            self,
            failures,
            "a manifest-protected source artifact retains distributable bytes",
        )

    def test_source_inventories_do_not_embed_permission_scoped_text(self) -> None:
        """Text-free provenance may remain; its protected wording may not."""
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected)
        failures: list[str] = []
        for path in sorted(SOURCE_INVENTORIES.glob("*.toml")):
            document = tomllib.loads(path.read_text(encoding="utf-8"))
            failures.extend(
                source_inventory_findings(
                    document, identities, str(repository_relative(path))
                )
            )
        assert_no_findings(
            self,
            failures,
            "a source overlay cannot retain words barred from public Git",
        )

    def test_palm_simple_entrance_has_exact_mixed_rights_witness_metadata(self) -> None:
        """The official exemplar closes no-exemplar without clearing its body."""
        document = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        rows = [
            row
            for row in document.get("untranslated") or []
            if all(row.get(field) == value for field, value in PALM_SIMPLE_TARGET.items())
        ]
        self.assertEqual(len(rows), 1, "Palm Simple Entrance disposition is not unique")
        row = rows[0]
        self.assertFalse(
            set(row) & FDLC_BODY_FIELDS,
            "Palm Simple Entrance witness metadata must remain text-free",
        )
        self.assertNotIn(
            "rights", row, "one rights token would overstate the interleaved body"
        )
        self.assertNotIn(
            "source_id", row, "the row must not assign one owner to the whole body"
        )
        self.assertEqual(row.get("availability"), "unavailable")
        self.assertEqual(
            row.get("reason"),
            {
                "kind": "rights-withheld",
                "source_id": PALM_SIMPLE_PASSAGE_ID,
                "surfaces": [
                    "site-display",
                    "corpus-data",
                    "public-git",
                    "command-line",
                    "download",
                ],
            },
        )
        self.assertEqual(row.get("witness_artifact_id"), PALM_SIMPLE_ARTIFACT_ID)
        self.assertEqual(row.get("witness_passage_id"), PALM_SIMPLE_PASSAGE_ID)
        self.assertEqual(row.get("verified_on_page"), "2026-08-21")
        self.assertEqual(row.get("verified_artifact_page"), 44)
        self.assertEqual(row.get("verified_printed_page"), "36")
        self.assertEqual(
            row.get("quarantined_text_sha256"), [PALM_SIMPLE_QUARANTINE_SHA256]
        )
        note = str(row.get("note") or "")
        for marker in (
            "Third Form: The Simple Entrance",
            "Psalm 23:9-10",
            "Revised Grail",
            "GIA Publications",
            "No wording is retained",
        ):
            self.assertIn(marker, note)

    def test_false_icel_gospel_acclamations_are_typed_text_free_candidates(self) -> None:
        """Lectionary candidates cannot inherit the Antiphonary's permission.

        Since 2026-11-02 (0ba4c1db0f), 2026-11-13 (c4da57836c) and 2026-11-14
        (7fc9db1a59) older public-domain English stands in all six places. The
        rejection itself is conserved in `english_quarantine.baseline`.
        """
        document = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        unavailable = document.get("untranslated") or []
        failures: list[str] = []
        for (
            target,
            detector,
            quarantine_digest,
            _,
        ) in FALSE_ICEL_ACCLAMATION_CANDIDATES:
            label = tuple(target.values())
            place = ledger_target(target)
            baseline = quarantine_baseline_rows(document, place)
            self.assertEqual(len(baseline), 1, label)
            self.assertEqual(
                baseline[0].get("source_provenance"),
                {"rejected_detectors": [detector]},
                label,
            )
            self.assertEqual(
                baseline[0].get("quarantined_text_sha256"), [quarantine_digest], label
            )
            self.assertFalse(set(baseline[0]) & FDLC_BODY_FIELDS, label)
            self.assertIn(quarantine_digest, postconciliar_quarantine_hashes(), label)
            rows = [
                row
                for row in unavailable
                if all(row.get(field) == value for field, value in target.items())
            ]
            if not rows:
                failures.extend(lawful_replacement_findings(document, place))
                continue
            self.assertEqual(len(rows), 1, label)
            row = rows[0]
            self.assertEqual(row.get("reason"), {"kind": "no-exemplar"}, label)
            self.assertEqual(row.get("rejected_detectors"), [detector], label)
            self.assertEqual(
                row.get("quarantined_text_sha256"), [quarantine_digest], label
            )
            self.assertFalse(set(row) & FDLC_BODY_FIELDS, label)
            for field in (
                "rights",
                "source_id",
                "witness",
                "witness_artifact_id",
                "witness_passage_id",
            ):
                self.assertNotIn(field, row, (label, field))
            note = str(row.get("note") or "")
            for marker in (
                "ICEL Antiphonary contains no Gospel Acclamations",
                "rejected source candidate",
                "Lectionary / Confraternity of Christian Doctrine",
                "authoritative redistributable",
                "No English wording is retained",
            ):
                self.assertIn(marker, note, (label, marker))
            self.assertFalse(
                english_entries(document, place),
                f"{label}: a false-ICEL positive remains",
            )
        assert_no_findings(
            self,
            failures,
            "a rejected acclamation was replaced without its own lawful basis",
        )

    def test_palm_procession_metadata_preserves_verified_corrections(self) -> None:
        """Line count and spelling emendation remain explicit, text-free facts."""
        passage = tomllib.loads(PALM_PROCESSION_PASSAGE.read_text(encoding="utf-8"))
        context = normalized_words(str(passage.get("context") or ""))
        self.assertIn(
            "Antiphon 1, artifact page 41, is an ICEL antiphon of the Missal, "
            "three sense lines",
            context,
        )
        self.assertIn("blesssed -> blessed", context)

        document = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        failures: list[str] = []
        for proper in ("Procession Antiphon 1", "Procession Antiphon 2"):
            place = ("palm-sunday", "main", proper, "all", 1)
            baseline = quarantine_baseline_rows(document, place)
            self.assertEqual(len(baseline), 1, proper)
            self.assertEqual(
                baseline[0]["source_provenance"].get("witness_passage_id"),
                PALM_PROCESSION_PASSAGE_ID,
            )
            self.assertTrue(
                set(baseline[0]["quarantined_text_sha256"])
                <= postconciliar_quarantine_hashes(),
                proper,
            )
            held = [
                row
                for row in document.get("untranslated") or []
                if ledger_target(row) == place and row.get("lang") == "en"
            ]
            if not held:
                # Since 2026-11-02 (0ba4c1db0f) both places carry Lasance and
                # Walsh 1945, a public-domain hand missal, not the ICEL text.
                failures.extend(lawful_replacement_findings(document, place))
                continue
            self.assertEqual(len(held), 1, proper)
            note = str(held[0].get("note") or "")
            self.assertEqual(
                held[0].get("witness_passage_id"), PALM_PROCESSION_PASSAGE_ID
            )
            self.assertIn("three sense lines", note, proper)
            if proper == "Procession Antiphon 2":
                self.assertIn("blesssed -> blessed", note)
        assert_no_findings(
            self,
            failures,
            "a procession antiphon was replaced without its own lawful basis",
        )

    def test_fdlc_container_metadata_is_fail_closed_and_text_free(self) -> None:
        """FDLC container records neither clear the PDFs nor quote the orations.

        Until 2026-11-30 the library held one FDLC work with two editions. A 2014
        edition (e2003a9545) and four more works (155bb86619, 238e595c92,
        20676c43ff, e2003a9545) have come since. Every record is read, so a later
        one falls under the same rules without a new count here.
        """
        source_paths = sorted(FDLC_ROOT.rglob("*.toml"))
        known = {
            FDLC_WORK_ROOT / "work.toml",
            *(FDLC_WORK_ROOT / "editions" / name / "edition.toml"
              for name in FDLC_FIRST_EDITIONS),
        }
        self.assertEqual(known - set(source_paths), set(), "FDLC source graph lost a record")
        editions = {
            tomllib.loads(path.read_text(encoding="utf-8"))["id"]
            for path in FDLC_ROOT.glob("*/editions/*/edition.toml")
        }
        projections = fdlc_public_editions()
        self.assertEqual(
            set(projections), editions, "FDLC public edition projection is incomplete"
        )

        failures: list[str] = []
        texts = [
            (str(repository_relative(path)), decoded_text(path)) for path in source_paths
        ] + [
            (path, json.dumps(document, ensure_ascii=False, indent=1))
            for path, document in projections.values()
        ]
        for label, value in texts:
            self.assertIsNotNone(value, f"{label}: FDLC metadata is not UTF-8 text")
            assert value is not None
            failures.extend(protected_snippet_findings(value, label))
            if re.search(r"\(c\)\s*2010\b", value, re.IGNORECASE):
                failures.append(f"{label}: substitutes (c) for the copyright symbol")
            if re.search(r"\b(?:standing|permission)\b", value, re.IGNORECASE):
                failures.append(
                    f"{label}: FDLC container metadata reasons from a permission claim"
                )
            if "passed through a model" in value.casefold():
                failures.append(f"{label}: asserts an unprovable model-handling fact")

        # The reflections embed ICEL orations; the other works are not that series.
        for path in sorted(FDLC_WORK_ROOT.glob("editions/*/edition.toml")):
            edition = tomllib.loads(path.read_text(encoding="utf-8"))
            label = str(repository_relative(path))
            if edition.get("translators"):
                failures.append(
                    f"{label}: attributes the composite reflection edition to a translator"
                )
            authority = str(edition.get("authority") or "")
            if not all(
                marker in authority
                for marker in (
                    "Federation of Diocesan Liturgical Commissions",
                    "embedded excerpts",
                    "translation rightsholder",
                )
            ):
                failures.append(f"{label}: does not distinguish container and text layers")

        assert_no_findings(
            self,
            failures,
            "FDLC source metadata is not a fail-closed, text-free container record",
        )

    def test_fdlc_artifact_types_layers_and_projection_match(self) -> None:
        """Mirrored PDFs and publisher-issued PDFs remain distinct."""
        manifests = [
            (path, tomllib.loads(path.read_text(encoding="utf-8")))
            for path in sorted(FDLC_ROOT.glob("*/editions/*/artifacts/*/artifact.toml"))
        ]
        self.assertEqual(
            set(FDLC_ARTIFACTS.values()) - {record.get("id") for _, record in manifests},
            set(),
            "one of the first eight FDLC artifacts is gone",
        )
        by_edition: dict[str, list[tuple[Path, dict]]] = defaultdict(list)
        failures: list[str] = []
        for path, record in manifests:
            label = str(repository_relative(path))
            edition_id = str(record.get("edition_id") or "")
            by_edition[edition_id].append((path, record))
            # Since 2026-11-30 the newer records say restricted/restricted, which
            # withholds at least as much as the first eight remote/unresolved ones.
            custody = (record.get("storage"), record.get("rights_status"))
            allowed = (
                {("remote", "unresolved")}
                if record.get("id") in FDLC_ARTIFACTS.values()
                else {("remote", "unresolved"), ("restricted", "restricted")}
            )
            if custody not in allowed:
                failures.append(f"{label}: storage and rights {custody!r} are not withheld")
            for key, expected in (
                ("media_type", "application/pdf"),
                ("indexable", False),
            ):
                if record.get(key) != expected:
                    failures.append(f"{label}: {key} is not {expected!r}")
            if record.get("path"):
                failures.append(f"{label}: unresolved FDLC PDF declares a payload path")

            source_url = str(record.get("source_url") or "")
            mirrored = "www.evdio.org" in source_url
            if mirrored:
                if record.get("artifact_type") != "rehosted-pdf":
                    failures.append(f"{label}: Evansville mirror is not rehosted-pdf")
            else:
                if "fdlc.org" not in source_url:
                    failures.append(f"{label}: artifact is tied to neither FDLC nor its mirror")
                if record.get("artifact_type") not in (
                    {"publisher-issued-pdf"}
                    if record.get("id") in FDLC_ARTIFACTS.values()
                    else {"publisher-issued-pdf", "publisher-pdf"}
                ):
                    failures.append(f"{label}: official FDLC artifact type drifted")
            if "2012-2013-collects" in edition_id and not mirrored:
                failures.append(f"{label}: 2012 artifact is not tied to its mirror")
            if "2016-collect-and-prayer" in edition_id and mirrored:
                failures.append(f"{label}: 2016 artifact is not tied to FDLC")

            if FDLC_WORK_ROOT not in path.parents:
                continue
            provenance = str(record.get("provenance") or "")
            if not all(
                marker in provenance
                for marker in ("rendered page images", "text layer", "only as a locator")
            ):
                failures.append(f"{label}: visual-check provenance is incomplete")
            rights_basis = re.sub(
                r"\s+", " ", str(record.get("rights_basis") or "")
            ).strip()
            required_layers = (
                "FDLC compilation",
                "contributor-authored",
                "ICEL",
                "composite PDF",
            )
            if mirrored:
                required_layers += ("artwork or images", "rehosted-byte provenance")
            else:
                required_layers += ("Archdiocese of Chicago",)
                if any(token in str(record.get("id") or "") for token in ("78c", "78d")):
                    required_layers += ("Paul Turner", "World Library Publications")
            for marker in required_layers:
                if marker not in rights_basis:
                    failures.append(f"{label}: rights basis omits {marker!r}")

        projections = fdlc_public_editions()
        for edition_id, records in by_edition.items():
            if edition_id not in projections:
                failures.append(f"{edition_id}: public source projection is absent")
                continue
            projection_path, document = projections[edition_id]
            projected = {
                row.get("id"): row for row in document.get("artifacts") or []
            }
            expected_ids = {record.get("id") for _, record in records}
            if set(projected) != expected_ids:
                failures.append(f"{projection_path}: projected artifact ids drift")
                continue
            for _, record in records:
                row = projected[record["id"]]
                for source_key, public_key in (
                    ("artifact_type", "artifact_type"),
                    ("media_type", "media_type"),
                    ("storage", "storage"),
                    ("rights_status", "rights"),
                    ("rights_jurisdiction", "rights_jurisdiction"),
                    ("source_url", "source_url"),
                    ("retrieved", "retrieved"),
                    ("byte_size", "byte_size"),
                    ("page_count", "page_count"),
                ):
                    if row.get(public_key) != record.get(source_key):
                        failures.append(
                            f"{projection_path}: {record['id']} "
                            f"{public_key} does not match its manifest"
                        )

        assert_no_findings(
            self,
            failures,
            "FDLC artifact provenance or public projection drifted",
        )

    def test_fdlc_inventory_uses_date_inference_and_hash_only_rows(self) -> None:
        """The inventory preserves provenance without overstating the witness."""
        document = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        sources = {
            row.get("id"): row
            for row in document.get("sources") or []
            if str(row.get("id") or "").startswith("fdlc-mystagogy-")
        }
        self.assertEqual(set(sources), {"fdlc-mystagogy-2012", "fdlc-mystagogy-2016"})
        failures: list[str] = []
        for source_id, row in sources.items():
            basis = str(row.get("attests_basis") or "")
            if row.get("attests_kind") != "date-bound":
                failures.append(f"{source_id}: attestation is not date-bound")
            for marker in ("repeated page acknowledgment", "© 2010", "date inference"):
                if marker not in basis:
                    failures.append(f"{source_id}: attestation omits {marker!r}")
            if "(c) 2010" in basis:
                failures.append(f"{source_id}: historical notice uses ASCII (c)")

        held = [
            row
            for row in document.get("untranslated") or []
            if str(row.get("witness") or "").startswith("fdlc-mystagogy-")
        ]
        self.assertEqual(
            len(FDLC_QUARANTINE_EVIDENCE),
            40,
            "the independent FDLC evidence fixture is incomplete",
        )
        # All forty removals stay on record. Between 2026-11-02 (0ba4c1db0f) and
        # 2026-12-26 (1c3b9f4828) eighteen of the places received project study
        # English from old Latin witnesses, which closed their open rows.
        quarantined = postconciliar_quarantine_hashes()
        for target, evidence in FDLC_QUARANTINE_EVIDENCE.items():
            baseline = quarantine_baseline_rows(document, target[:5])
            if [
                (
                    row["source_provenance"].get("witness_artifact_id"),
                    row["source_provenance"].get("verified_artifact_page"),
                    *row["quarantined_text_sha256"],
                )
                for row in baseline
            ] != [evidence]:
                failures.append(f"FDLC removal record drifted for {target!r}")
            if evidence[2] not in quarantined:
                failures.append(f"FDLC removed text is no longer guarded: {target!r}")
        actual_evidence = {}
        actual_antecedents = {}
        for index, row in enumerate(held):
            label = f"FDLC held row {index}"
            unknown = sorted(set(row) - FDLC_QUARANTINE_FIELDS)
            if unknown:
                failures.append(f"{label}: unreviewed fields {', '.join(unknown)}")
            body_fields = sorted(set(row) & FDLC_BODY_FIELDS)
            if body_fields:
                failures.append(
                    f"{label}: prose-bearing fields {', '.join(body_fields)}"
                )
            if row.get("availability") != "unavailable":
                failures.append(f"{label}: availability is not unavailable")
            if row.get("rights") != "permission":
                failures.append(f"{label}: translation rights basis is not permission")
            reason = row.get("reason") or {}
            if not isinstance(reason, dict):
                failures.append(f"{label}: reason is not an object")
                reason = {}
            if set(reason) != {"kind", "source_id", "surfaces"}:
                failures.append(f"{label}: reason fields are not fail-closed")
            if reason.get("kind") != "rights-withheld":
                failures.append(f"{label}: reason is not rights-withheld")
            if reason.get("source_id") != row.get("source_id"):
                failures.append(f"{label}: reason and row source ids differ")
            if reason.get("surfaces") != [
                "corpus-data",
                "public-git",
                "command-line",
                "download",
            ]:
                failures.append(f"{label}: withheld surfaces drifted")
            if row.get("verified_on_page") != "2026-08-26":
                failures.append(f"{label}: exact-artifact verification date drifted")
            if row.get("note") != FDLC_QUARANTINE_NOTE:
                failures.append(f"{label}: quarantine note is unreviewed prose")

            target = tuple(row.get(field) for field in FDLC_TARGET_FIELDS)
            if not all(isinstance(value, str) for value in target[:4] + target[5:]):
                failures.append(f"{label}: target string fields are malformed")
            if type(target[4]) is not int or target[4] < 1:
                failures.append(f"{label}: target occurrence is not a positive integer")
            digests = row.get("quarantined_text_sha256") or []
            if not (
                isinstance(digests, list)
                and len(digests) == 1
                and re.fullmatch(r"[0-9a-f]{64}", str(digests[0]))
            ):
                failures.append(f"{label}: quarantine hash is invalid")
                continue
            evidence = (
                row.get("witness_artifact_id"),
                row.get("verified_artifact_page"),
                digests[0],
            )
            artifact_id = str(evidence[0] or "")
            expected_source = (
                "edition." + artifact_id.removeprefix("artifact.").rsplit(".", 1)[0]
            )
            expected_witness = (
                "fdlc-mystagogy-2012"
                if ".2012-2013-collects." in artifact_id
                else "fdlc-mystagogy-2016"
            )
            if row.get("source_id") != expected_source:
                failures.append(f"{label}: artifact and source edition differ")
            if row.get("witness") != expected_witness:
                failures.append(f"{label}: artifact and witness class differ")
            if target in actual_evidence:
                failures.append(f"{label}: duplicate target {target!r}")
            actual_evidence[target] = evidence
            antecedent_fields = {
                field: row[field]
                for field in (
                    "antecedent_calendar",
                    "antecedent_mass",
                    "antecedent_proper",
                    "relation",
                )
                if field in row
            }
            if antecedent_fields:
                actual_antecedents[target] = antecedent_fields

        expected_antecedents = {
            ("ot-32", "main", "Prayer after Communion", "all", 1, "en", "body"): {
                "antecedent_calendar": "roman-1962",
                "antecedent_mass": "pentecost-18",
                "antecedent_proper": "Postcommunion",
                "relation": "revised",
            },
            ("ot-33", "main", "Prayer after Communion", "all", 1, "en", "body"): {
                "antecedent_calendar": "roman-1962",
                "antecedent_mass": "pentecost-22",
                "antecedent_proper": "Postcommunion",
                "relation": "revised",
            },
        }
        # ot-32 and ot-33 left the open rows on 2026-11-13 (c4da57836c); the
        # antecedents they had are conserved with the removal records.
        conserved = {
            target: {
                field: value
                for row in quarantine_baseline_rows(document, target[:5])
                for field, value in row["source_provenance"].items()
                if field.startswith("antecedent_") or field == "relation"
            }
            for target in FDLC_QUARANTINE_EVIDENCE
        }
        if {key: value for key, value in conserved.items() if value} != expected_antecedents:
            failures.append(f"FDLC conserved antecedents drifted: {conserved!r}")
        if actual_antecedents != {
            target: value
            for target, value in expected_antecedents.items()
            if target in actual_evidence
        }:
            failures.append(
                "FDLC text-free revised antecedents drifted: "
                f"{actual_antecedents!r}"
            )
        roman = yaml.safe_load(
            (
                ROOT
                / "src"
                / "sources"
                / "calendars"
                / "roman-1962"
                / "propers.yaml"
            ).read_text(encoding="utf-8")
        )
        roman_masses = {
            mass.get("key"): mass
            for section in (roman.get("sections") or {}).values()
            if isinstance(section, dict)
            for mass in section.get("masses") or []
            if isinstance(mass, dict)
        }
        for target, antecedent in expected_antecedents.items():
            source_mass = roman_masses.get(antecedent["antecedent_mass"]) or {}
            source_propers = [
                proper
                for proper in source_mass.get("propers") or []
                if isinstance(proper, dict)
                and proper.get("name") == antecedent["antecedent_proper"]
            ]
            if len(source_propers) != 1:
                failures.append(
                    f"FDLC antecedent target {target!r} resolves to "
                    f"{len(source_propers)} Roman-1962 propers"
                )

        unexpected = sorted(set(actual_evidence) - set(FDLC_QUARANTINE_EVIDENCE))
        for target in sorted(set(FDLC_QUARANTINE_EVIDENCE) - set(actual_evidence)):
            failures.extend(lawful_replacement_findings(document, target[:5]))
        for target in actual_evidence:
            if english_entries(document, target[:5]):
                failures.append(f"FDLC held row also has published English: {target!r}")
        if unexpected:
            failures.append(f"FDLC evidence targets unreviewed: {unexpected!r}")
        for target in sorted(set(actual_evidence) & set(FDLC_QUARANTINE_EVIDENCE)):
            if actual_evidence[target] != FDLC_QUARANTINE_EVIDENCE[target]:
                failures.append(
                    f"FDLC evidence drifted for {target!r}: "
                    f"{actual_evidence[target]!r}"
                )

        assert_no_findings(
            self,
            failures,
            "FDLC inventory provenance or text quarantine drifted",
        )

    def test_current_sources_have_no_protected_collect_fragments_or_stale_claims(
        self,
    ) -> None:
        """Removed ICEL snippets and former publication claims stay removed."""
        contradiction = re.compile(
            r"\b(?:publishable|may be published)\b.{0,500}?"
            r"\b(?:not|nothing)\s+(?:is\s+)?landed\b",
            re.IGNORECASE | re.DOTALL,
        )
        failures = []
        for path in tracked_files(
            "src/sources/calendars/postconciliar/propers.yaml"
        ):
            value = decoded_text(path)
            if value is None:
                continue
            label = str(repository_relative(path))
            failures.extend(protected_snippet_findings(value, label))
            for match in contradiction.finditer(value):
                line = value.count("\n", 0, match.start()) + 1
                failures.append(
                    f"{label}:{line}: obsolete publishable-but-not-landed claim"
                )
        assert_no_findings(
            self,
            failures,
            "current source retains protected wording or obsolete publication prose",
        )

    def test_calendar_rubric_sources_keep_only_authorized_historical_latin(
        self,
    ) -> None:
        """Modern/1962 bodies are quarantined; two pre-1955 statements remain."""
        failures = []
        for calendar in RUBRICS_ALLOWED_LATIN_PATHS:
            path = RUBRICS_SOURCE_ROOT / calendar / "rubrics.yaml"
            document = yaml.safe_load(path.read_text(encoding="utf-8"))
            failures.extend(
                rubric_latin_findings(
                    document, calendar, str(repository_relative(path))
                )
            )
        assert_no_findings(
            self,
            failures,
            "a calendar-rubrics source retains unauthorized Latin wording",
        )


def public_english_at(document: dict, target: dict) -> list[dict]:
    """The English rows the public Propers show at one exact place."""
    rows = []
    for mass in document["masses"]:
        if mass.get("key") != target["mass"]:
            continue
        for owner in (mass, *(mass.get("forms") or [])):
            for proper in owner.get("propers") or []:
                if (
                    proper.get("name") != target["proper"]
                    or proper.get("form_id", "main") != target["form_id"]
                ):
                    continue
                bodies = (
                    [proper]
                    if target["cycle"] == "all"
                    else [(proper.get("cycles") or {}).get(target["cycle"]) or {}]
                )
                rows.extend(
                    row
                    for body in bodies
                    for row in body.get("translations") or []
                    if row.get("lang") == target["lang"] and row.get("text")
                )
    return rows


class PublicDataBoundary(unittest.TestCase):
    def test_palm_simple_entrance_projects_only_a_restricted_state(self) -> None:
        """Its exact witness remains private audit metadata, never browser payload."""
        path = data_file("structure/propers/postconciliar.json")
        encoded = public_text(path)
        document = json.loads(encoded)
        public_target = {
            field: value
            for field, value in PALM_SIMPLE_TARGET.items()
            if field != "lang"
        }
        rows = [
            row
            for _, row in walk_json(document)
            if row.get("target") == public_target
            and row.get("lang") == PALM_SIMPLE_TARGET["lang"]
        ]
        self.assertTrue(rows, "Palm Simple Entrance restricted state is not projected")
        for row in rows:
            self.assertEqual(set(row), {"target", "lang", "state"})
            self.assertEqual(row.get("state"), "rights-restricted")
        # Registered Missal citations (b769501160) may name the Antiphonary for
        # other places. Nothing else in the file may.
        cited = missal_bibliography().metadata(
            path.relative_to(STRUCTURE_ROOT.parent).parts, document
        )
        self.assertEqual(
            identities_in(
                document,
                {PALM_SIMPLE_ARTIFACT_ID, PALM_SIMPLE_PASSAGE_ID},
                bibliography=cited,
            ),
            [],
        )
        assert_no_findings(
            self,
            protected_text_findings(
                encoded,
                set(),
                str(repository_relative(path)),
                path=path,
                text_fingerprints=frozenset({PALM_SIMPLE_NORMALIZED_SHA256}),
            ),
            "the mixed-rights Palm body reached browser data",
        )

    def test_false_icel_acclamations_project_only_unavailable_states(self) -> None:
        """Rejected Lectionary candidates expose neither bodies nor audit data.

        A place is either still unavailable, or shows exactly the lawful English
        that the ledger now holds for it (0ba4c1db0f, c4da57836c, 7fc9db1a59).
        """
        path = data_file("structure/propers/postconciliar.json")
        encoded = public_text(path)
        document = json.loads(encoded)
        ledger = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        for target, _, _, _ in FALSE_ICEL_ACCLAMATION_CANDIDATES:
            label = tuple(target.values())
            public_target = {
                field: value for field, value in target.items() if field != "lang"
            }
            rows = [
                row
                for _, row in walk_json(document)
                if row.get("target") == public_target
                and row.get("lang") == target["lang"]
            ]
            for row in rows:
                self.assertEqual(set(row), {"target", "lang", "state"})
                self.assertEqual(row.get("state"), "unavailable")
            entries = english_entries(ledger, ledger_target(target))
            if not entries:
                self.assertTrue(rows, label)
                continue
            self.assertEqual(rows, [], label)
            self.assertEqual(
                {
                    (row.get("rights"), hashlib.sha256(row["text"].encode()).hexdigest())
                    for row in public_english_at(document, target)
                },
                {
                    (row["rights"], hashlib.sha256(row["text"].encode()).hexdigest())
                    for _, row in entries
                },
                f"{label}: the reader does not show the ledger's own English",
            )
        findings = protected_text_findings(
            encoded,
            set(),
            str(repository_relative(path)),
            path=path,
            text_fingerprints=FALSE_ICEL_ACCLAMATION_SHA256 - ADMITTED_LATIN_RELEASES,
        )
        assert_no_findings(
            self,
            findings,
            "a rejected false-ICEL Gospel Acclamation reached browser data",
        )

    def test_tracked_agent_handoffs_have_no_protected_text_payload(self) -> None:
        """Review bundles are tracked downloads, not a bypass around source policy."""
        paths = tracked_files("build/agent-handoffs")
        self.assertTrue(paths, "no tracked agent-handoff evidence was found")
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected) | ellc_identities()
        unresolved_body_hashes = unresolved_latin_body_hashes()
        self.assertTrue(
            unresolved_body_hashes,
            "the Latin publication inventories yielded no fail-closed body hashes",
        )
        failures = []
        textual = 0
        pdftotext = shutil.which("pdftotext")
        for path in paths:
            suffix = path.suffix.casefold()
            if suffix == ".zip":
                failures.extend(
                    archive_protected_findings(
                        path,
                        identities,
                        pdftotext=pdftotext,
                        exact_text_fingerprints=unresolved_body_hashes,
                    )
                )
                continue
            if suffix in HANDOFF_OPAQUE_SUFFIXES:
                failures.append(
                    f"{repository_relative(path)}: opaque binary handoff payload "
                    f"{suffix or '<none>'} must remain in ignored review output"
                )
                continue
            value = decoded_text(path)
            if value is None:
                failures.append(
                    f"{repository_relative(path)}: unclassified binary handoff payload"
                )
                continue
            textual += 1
            failures.extend(
                protected_text_findings(
                    value,
                    identities,
                    str(repository_relative(path)),
                    path=path,
                    exact_text_fingerprints=unresolved_body_hashes,
                )
            )
            relative = str(repository_relative(path))
            if path.suffix.casefold() == ".json":
                try:
                    document = json.loads(value)
                except json.JSONDecodeError as error:
                    if "/candidate/browse/structure/" in f"/{relative}":
                        failures.append(f"{relative}: invalid candidate JSON: {error}")
                else:
                    failures.extend(
                        candidate_browse_structure_findings(
                            document,
                            relative,
                            identities,
                            relative,
                        )
                    )
        self.assertGreater(textual, 0, "the tracked handoff corpus had no UTF-8 text")
        # No handoff ZIP is tracked any longer. The 25 duplicate archives went
        # with the owner-authorized history rewrite of 2026-09-04 recorded in
        # guidance/repository.md (a94664026), so a count of them cannot be
        # required. A ZIP tracked again is still opened and scanned above, and
        # test_handoff_archive_mutation_rejects_every_opaque_member proves that
        # scan fails on a synthetic archive.
        assert_no_findings(
            self,
            failures,
            "a tracked agent handoff retains a protected textual payload",
        )

    def test_source_browser_has_no_protected_text_projection(self) -> None:
        """The Sources reader is another browser/download surface."""
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected)
        registered = frozenset(source_record_paths()) - identities
        failures: list[str] = []
        passages = 0
        for path, pack in public_source_packs("text_packs"):
            passages += len(pack)
            # An identity absent from the whole pack is absent from each row.
            within = set(identities_in(pack, identities))
            failures.extend(
                source_inventory_findings(
                    pack,
                    within,
                    str(repository_relative(path)),
                    registered=registered,
                )
            )
        self.assertEqual(
            passages,
            read_json("structure/sources/index.json")["counted"]["readable"],
            "the scan did not read every readable passage",
        )
        assert_no_findings(
            self,
            failures,
            "the Sources browser projects protected text",
        )

    def test_calendar_rubrics_fresh_and_tracked_are_rights_sanitized(self) -> None:
        """The browser/download rubric corpus is text- and provenance-free."""
        scratch = ROOT / ".scratch"
        scratch.mkdir(exist_ok=True)
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected)
        failures: list[str] = []
        with tempfile.TemporaryDirectory(
            prefix="rubrics-rights-", dir=scratch
        ) as temporary:
            fresh_root = Path(temporary)
            run = subprocess.run(
                [
                    str(TPT),
                    "calendar-rubrics",
                    "structure",
                    "--out",
                    str(fresh_root),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(
                run.returncode,
                0,
                f"fresh calendar-rubrics structure refused:\n{run.stdout}{run.stderr}",
            )
            fresh_public = fresh_root / "structure" / "rubrics"
            for surface, root in (
                ("fresh", fresh_public),
                ("tracked", RUBRICS_PUBLIC_ROOT),
            ):
                for calendar in RUBRICS_ALLOWED_LATIN_PATHS:
                    path = root / f"{calendar}.json"
                    document = json.loads(path.read_text(encoding="utf-8"))
                    failures.extend(
                        public_rubric_findings(
                            document,
                            calendar,
                            identities,
                            f"{surface} {repository_relative(path) if path.is_relative_to(ROOT) else path.name}",
                        )
                    )
                index = root / "index.json"
                document = json.loads(index.read_text(encoding="utf-8"))
                failures.extend(
                    public_rubric_findings(
                        document,
                        None,
                        identities,
                        f"{surface} rubrics/index.json",
                    )
                )
        assert_no_findings(
            self,
            failures,
            "public calendar rubrics retain protected wording or provenance",
        )

    def test_browser_and_download_json_carry_no_permission_or_icel_witness(self) -> None:
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected)
        ellc = ellc_identities()
        source = ellc_source_rows()
        bodies = ellc_bodies(source[2]) if source else {}
        authority = missal_bibliography()
        failures: list[str] = []
        files = public_liturgy_files()
        for calendar in RUBRICS_ALLOWED_LATIN_PATHS:
            for kind in ("ordinary", "propers"):
                self.assertIn(data_file(f"structure/{kind}/{calendar}.json"), files)
            self.assertTrue(
                any(path.parent == STRUCTURE_ROOT / "propers/mass-packs" / calendar
                    for path in files),
                f"{calendar}: no Mass pack was found",
            )
        for path in files:
            document = public_json(path)
            parts = path.relative_to(STRUCTURE_ROOT.parent).parts
            bibliography = authority.metadata(parts, document)
            failures.extend(
                public_liturgy_findings(
                    document,
                    identities,
                    ellc,
                    str(repository_relative(path)),
                    bodies,
                    bibliography=bibliography,
                )
            )
        assert_no_findings(
            self,
            failures,
            "browser data is itself a public, downloadable corpus",
        )

    def test_ellc_source_study_exception_keeps_notice_and_sense_lines(self) -> None:
        """ELLC may remain as labeled study material, never as a Missal offer."""
        source = ellc_source_rows()
        if source is None:
            leaked = []
            identities = ellc_identities()
            for path, pack in public_source_packs("text_packs"):
                if identities_in(pack, identities):
                    leaked.append(str(repository_relative(path)))
            self.assertEqual(
                leaked,
                [],
                "a source-study text projection survives without its ELLC payload",
            )
            return
        _, record, rows = source
        assert_no_findings(
            self,
            ellc_source_study_findings(record, rows),
            "the ELLC source-study exception lost a licence condition",
        )
        projections = []
        for _, pack in public_source_packs("edition_packs"):
            projections.extend(
                (path, document)
                for path, document in pack.items()
                if (document.get("edition") or {}).get("id") == ELLC_EDITION_ID
            )
        self.assertEqual(len(projections), 1, "ELLC source-study edition projection drifted")
        path, document = projections[0]
        artifacts = {
            artifact.get("id"): artifact
            for artifact in document.get("artifacts") or []
            if isinstance(artifact, dict)
        }
        projected = artifacts.get(record.get("id"))
        self.assertIsNotNone(projected, f"{path}: ELLC source-study artifact is absent")
        assert isinstance(projected, dict)
        self.assertEqual(
            projected.get("rights_basis"),
            record.get("rights_basis"),
            "the source-study view altered the required notice",
        )
        self.assertEqual(
            projected.get("notes"),
            record.get("notes"),
            "the source-study view lost its non-recitation label",
        )

    def test_registered_protected_artifacts_are_not_public_downloads(self) -> None:
        """No exact protected artifact or private identity reaches a download."""
        protected = protected_artifact_manifests()
        ellc = ellc_manifests()
        identities = protected_artifact_identities(protected) | ellc_identities(ellc)
        paths = files_under(*DOWNLOAD_ROOTS)
        pdftotext = shutil.which("pdftotext")
        self.assertIsNotNone(pdftotext, "pdftotext is required to scan public PDFs")
        assert_no_findings(
            self,
            download_findings(
                paths,
                protected_digests([*protected, *ellc]),
                identities,
                text_fingerprints=POSTCONC_QUARANTINE_PUBLIC_SHA256,
                pdftotext=pdftotext,
                # The packs carry the registered Missal citations that b769501160
                # reviewed for the browser. Each is checked against its owner.
                citations=lambda path, document: (
                    missal_bibliography().metadata(
                        path.relative_to(STRUCTURE_ROOT.parent).parts, document
                    )
                    if path.is_relative_to(STRUCTURE_ROOT)
                    else {}
                ),
            ),
            "a protected artifact reached a download",
        )


class CliBoundary(unittest.TestCase):
    MARKER = "PROJECT-CREATED-RESTRICTED-CLI-PROBE"
    UNRESOLVED_MARKER = "PROJECT-CREATED-UNRESOLVED-CLI-PROBE"
    SOURCE_ID = "edition.catholic-church.missale-romanum.2010-english-icel-antiphonary"
    UNRESOLVED_SOURCE_ID = "edition.synthetic.unresolved-rights-probe"
    ARTIFACT_ID = (
        "artifact.catholic-church.missale-romanum."
        "2010-english-icel-antiphonary.antiphonary-pdf"
    )
    QUARANTINE_HASH = "f" * 64

    def run_tool(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(TPT), *arguments],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_postconciliar_quarantines_do_not_reach_cli(self) -> None:
        """Exact rejected bodies remain absent from every affected CLI mass."""
        masses = sorted(
            {
                target["mass"]
                for target, _, _, _ in FALSE_ICEL_ACCLAMATION_CANDIDATES
            }
            | {PALM_SIMPLE_TARGET["mass"]}
        )
        for mass in masses:
            with self.subTest(mass=mass):
                run = self.run_tool(
                    "mass-propers",
                    "show",
                    "--calendar",
                    "postconciliar",
                    "--mass",
                    mass,
                    "--lang",
                    "en",
                    "--format",
                    "json",
                )
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                assert_no_findings(
                    self,
                    protected_text_findings(
                        run.stdout,
                        set(),
                        f"mass-propers {mass} JSON",
                        path=Path("mass-propers.json"),
                        text_fingerprints=POSTCONC_QUARANTINE_PUBLIC_SHA256,
                        exact_text_fingerprints=postconciliar_quarantine_hashes(),
                    ),
                    f"mass-propers {mass} returned a quarantined body",
                )

    def assert_withheld_latin_capabilities(
        self,
        payload: object,
        targets: set[str],
        label: str,
        *,
        require_language_selection: bool,
    ) -> None:
        matches: dict[str, list[tuple[str, dict, object]]] = defaultdict(list)
        for address, row in walk_json(payload):
            latin = row.get("latin")
            if not isinstance(latin, dict) or latin.get("held") is not False:
                continue
            target = str(latin.get("target") or row.get("name") or "")
            if target in targets:
                matches[target].append(
                    (address, latin, row.get("language_selection"))
                )
        self.assertEqual(
            targets,
            set(matches),
            f"{label}: expected withheld Latin targets were not projected",
        )
        findings = []
        for target, rows in matches.items():
            for address, latin, selection in rows:
                findings.extend(
                    latin_capability_findings(
                        latin, f"{label} {address}.latin ({target})"
                    )
                )
                if require_language_selection:
                    findings.extend(
                        latin_capability_findings(
                            selection,
                            f"{label} {address}.language_selection ({target})",
                        )
                    )
        assert_no_findings(
            self,
            findings,
            f"{label} exposes withheld Latin wording or audit evidence",
        )

    def test_mass_propers_cli_redacts_restricted_words_in_every_format(self) -> None:
        """The maintenance CLI is an export surface, not a rights bypass."""
        scratch = ROOT / ".scratch"
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(
            prefix="triptych-rights-", dir=scratch
        ) as temporary:
            workspace = Path(temporary)
            calendar_root = workspace / "calendars"
            calendar = calendar_root / "demo"
            calendar.mkdir(parents=True)
            (calendar / "propers.yaml").write_text(
                textwrap.dedent(
                    f"""\
                    schema: triptych-calendar-masses/v1
                    calendar: demo
                    edition: Synthetic rights fixture
                    psalm_numbering: vulgate
                    sections:
                      '01':
                        kind: seasonal
                        masses:
                        - key: rights-probe
                          name: Rights probe
                          propers:
                          - name: Collect
                            source: composed
                            text: Excita testum.
                            translations:
                            - lang: en
                              rights: permission
                              source_id: {self.SOURCE_ID}
                              text: {self.MARKER}
                            - lang: en
                              rights: unresolved
                              source_id: {self.UNRESOLVED_SOURCE_ID}
                              text: {self.UNRESOLVED_MARKER}
                    """
                ),
                encoding="utf-8",
            )
            inventories = workspace / "inventories"
            inventories.mkdir()
            (inventories / "demo-proper-translations-v1.toml").write_text(
                textwrap.dedent(
                    f"""\
                    schema = "triptych-proper-translations/v1"
                    calendar = "demo"

                    [[untranslated]]
                    mass = "rights-probe"
                    form_id = "main"
                    proper = "Collect"
                    cycle = "all"
                    occurrence = 1
                    lang = "en"
                    extent = "body"
                    availability = "unavailable"
                    reason = {{ kind = "rights-withheld", source_id = "{self.SOURCE_ID}", surfaces = ["command-line"] }}
                    note = "Synthetic rights-withheld regression fixture."
                    rights = "permission"
                    witness = "icel-antiphonary-2010"
                    source_id = "{self.SOURCE_ID}"
                    witness_artifact_id = "{self.ARTIFACT_ID}"
                    verified_printed_page = 7
                    quarantined_text_sha256 = ["{self.QUARANTINE_HASH}"]
                    """
                ),
                encoding="utf-8",
            )

            outputs = {}
            for output_format in ("text", "yaml", "json"):
                run = self.run_tool(
                    "mass-propers",
                    "show",
                    "--root",
                    str(calendar_root),
                    "--calendar",
                    "demo",
                    "--mass",
                    "rights-probe",
                    "--lang",
                    "en",
                    "--format",
                    output_format,
                )
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                self.assertNotIn(self.MARKER, run.stdout, output_format)
                self.assertNotIn(self.UNRESOLVED_MARKER, run.stdout, output_format)
                self.assertNotIn(self.SOURCE_ID, run.stdout, output_format)
                self.assertNotIn(self.UNRESOLVED_SOURCE_ID, run.stdout, output_format)
                self.assertNotIn(self.ARTIFACT_ID, run.stdout, output_format)
                self.assertNotIn(self.QUARANTINE_HASH, run.stdout, output_format)
                self.assertNotIn("rights: permission", run.stdout, output_format)
                self.assertNotIn("rights: unresolved", run.stdout, output_format)
                outputs[output_format] = run.stdout

        synthetic_hashes = frozenset(
            hashlib.sha256(marker.encode("utf-8")).hexdigest()
            for marker in (self.MARKER, self.UNRESOLVED_MARKER)
        )
        for output_format, output in outputs.items():
            suffix = "yml" if output_format == "yaml" else output_format
            assert_no_findings(
                self,
                protected_text_findings(
                    output,
                    set(),
                    f"mass-propers synthetic {output_format}",
                    path=Path(f"mass-propers.{suffix}"),
                    text_fingerprints=frozenset(),
                    exact_text_fingerprints=synthetic_hashes,
                ),
                f"mass-propers {output_format} reintroduced a quarantined value",
            )

        self.assertIn("rights restricted", outputs["text"].lower())
        for output_format in ("yaml", "json"):
            self.assertIn("rights-restricted", outputs[output_format])
        machine = json.loads(outputs["json"])
        restricted = [
            row
            for _, row in walk_json(machine)
            if row.get("state") == "rights-restricted"
        ]
        self.assertTrue(restricted, "the CLI lost the typed restricted state")
        failures = [
            finding
            for index, row in enumerate(restricted)
            for finding in restricted_projection_findings(
                row, f"mass-propers JSON restricted row {index}"
            )
        ]
        assert_no_findings(
            self,
            failures,
            "mass-propers exposes source audit internals through its CLI",
        )

    def test_mass_today_machine_surface_contains_no_protected_witness(self) -> None:
        """The composed day payload must preserve the same fail-closed boundary."""
        run = self.run_tool(
            "mass-today",
            "show",
            "--date",
            "2027-03-21",
            "--calendar",
            "postconciliar",
            "--ordinary",
            "--format",
            "json",
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        payload = json.loads(run.stdout)
        protected = protected_artifact_manifests()
        source = ellc_source_rows()
        findings = public_liturgy_findings(
            payload,
            protected_artifact_identities(protected),
            ellc_identities(),
            "mass-today JSON",
            ellc_bodies(source[2]) if source else {},
            bibliography={
                key: fields
                for day in payload["days"]
                if day.get("ordinary")
                for key, fields in ordinary_citations(day["ordinary"]).items()
            },
        )
        assert_no_findings(
            self,
            findings,
            "mass-today reintroduced a protected witness",
        )

    def test_latin_unresolved_witnesses_are_text_free_public_capabilities(self) -> None:
        """Gaps stay text-free; Vianney alone now has an accepted Latin Collect.

        St Albert's three orations are published on the qualified (priority-6)
        basis for the 1962 reader and, since 2026-12-24 (b53308c0dc), for the 1920
        reader. Neither calendar withholds any Latin now, so the withheld exemplar
        is Advent I in the postconciliar reader, whose three orations are removed.
        """
        from tools.tests.test_roman_1962_octnov_commemoration_source_repair import phase5_owner
        from _proper_latin import (LatinKey, SURFACES, decision_for,
                                   publication_records, sanitize_proper)
        import _calendars
        calendar_root = ROOT / "src/sources/calendars"
        document = _calendars.load_document(calendar_root, "roman-1962")
        records, errors = publication_records(calendar_root, "roman-1962")
        self.assertEqual([], errors)
        vianney_key = LatinKey("s-ioannis-mariae-vianney-confessoris", "", "Collect", "", "", 1)
        accepted = phase5_owner(document, vianney_key, records)
        self.assertIn("sanctum Joannem Mariam", accepted["body"])
        self.assertTrue(accepted["body"].endswith("eundem Dominum.\n"))
        damaged = {"name": "Collect", "source": "composed",
                   "text": accepted["body"].replace("sanctum", "beatum", 1)}
        self.assertFalse(decision_for(vianney_key, damaged["text"], records).permits(SURFACES))
        refused = sanitize_proper(damaged, vianney_key, records, SURFACES)
        self.assertIsNone(refused.get("text"))
        self.assertTrue(refused["latin"]["withheld"])
        removed = {
            row["proper"]
            for row in tomllib.loads(
                (SOURCE_INVENTORIES / "postconciliar-proper-latin-provenance-v1.toml")
                .read_text(encoding="utf-8")
            )["entries"]
            if row.get("mass") == "advent-1" and row.get("body_status") == "removed"
        }
        self.assertEqual(
            {"Collect", "Prayer over the Offerings", "Prayer after Communion"}, removed
        )
        cases = (
            (
                "mass-propers Advent I",
                (
                    "mass-propers",
                    "show",
                    "--calendar",
                    "postconciliar",
                    "--mass",
                    "advent-1",
                    "--lang",
                    "la",
                    "--format",
                    "json",
                ),
                removed,
                False,
            ),
            (
                "mass-today Advent I",
                (
                    "mass-today",
                    "show",
                    "--date",
                    "2027-11-28",
                    "--calendar",
                    "postconciliar",
                    "--lang",
                    "la",
                    "--format",
                    "json",
                ),
                removed,
                True,
            ),
            # Schott1929 independently carries sanctum and Per eundem Dominum.
            # Secret/Postcommunion are inherited, not new local Vianney bodies.
            (
                "mass-propers Vianney",
                (
                    "mass-propers",
                    "show",
                    "--calendar",
                    "roman-1962",
                    "--mass",
                    "s-ioannis-mariae-vianney-confessoris",
                    "--lang",
                    "la",
                    "--format",
                    "json",
                ),
                {"Collect"},
                False,
            ),
            (
                "mass-today Vianney",
                (
                    "mass-today",
                    "show",
                    "--date",
                    "2028-08-08",
                    "--calendar",
                    "roman-1962",
                    "--lang",
                    "la",
                    "--format",
                    "json",
                ),
                {"Collect"},
                True,
            ),
        )
        for label, arguments, targets, requires_selection in cases:
            with self.subTest(surface=label):
                run = self.run_tool(*arguments)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                payload = json.loads(run.stdout)
                if "Vianney" not in label:
                    self.assert_withheld_latin_capabilities(
                        payload, targets, label,
                        require_language_selection=requires_selection,
                    )
                    continue
                self.assertEqual({"Collect"}, targets)
                if requires_selection:
                    masses = [row for _, row in walk_json(payload)
                              if row.get("key") == vianney_key.mass and
                              isinstance(row.get("propers"), list)]
                    self.assertTrue(masses, label)
                    groups = [mass["propers"] for mass in masses]
                else:
                    self.assertEqual(vianney_key.mass, payload["mass"]["key"])
                    groups = [payload["mass"]["propers"],
                              [row["proper"] | {"taken_from": row["taken_from"]}
                               for row in payload["appointed"]]]
                for group in groups:
                    self.assertEqual(1, sum(p.get("name") in targets for p in group))
                candidates = [p for group in groups for p in group]
                matches = [row for row in candidates if row.get("name") in targets]
                self.assertTrue(matches, label)
                for proper in matches:
                    self.assertEqual(accepted["body"], proper.get("text"), label)
                    self.assertIsNone(proper.get("taken_from"))
                    latin = proper["latin"]
                    self.assertIs(False, latin["withheld"])
                    self.assertEqual(accepted["body_sha256"], latin["text_sha256"])
                    self.assertEqual("collated", latin["provenance"]["status"])
                    self.assertEqual(accepted["source_id"], latin["provenance"]["source_id"])
                    self.assertEqual(accepted["verification_source_id"],
                                     latin["provenance"]["verification_source_id"])
                    self.assertEqual(("permitted", "public-domain"),
                                     (latin["publication"]["status"], latin["publication"]["basis"]))
                    self.assertEqual(accepted["publication_source_ids"],
                                     latin["publication"]["source_ids"])
                    self.assertEqual(set(SURFACES), set(latin["publication"]["surfaces"]))
                    if requires_selection:
                        self.assertEqual(
                            {"available": True, "complete": True, "held": True,
                             "requested": "la", "status": "full-text",
                             "texts": [{"lang": "la", "text": accepted["body"]}]},
                            proper["language_selection"],
                        )
                # The two inherited orations must still identify their Common owner.
                inherited = [row for row in candidates
                             if row.get("name") in {"Secret", "Postcommunion"} and
                             isinstance(row.get("taken_from"), dict)]
                self.assertEqual({"Secret", "Postcommunion"}, {r["name"] for r in inherited})
                self.assertTrue(all(r["taken_from"]["mass"] ==
                                    "commune-confessoris-non-pontificis-1" for r in inherited))
        # St Albert carries the qualified words with the adopted record's notice,
        # never as plain public domain, and the 1920 reader has no other carrier
        # than the one that was reviewed for 1962.
        carriers = {}
        for calendar in ("roman-1962", "roman-pre-1955"):
            run = self.run_tool("mass-propers", "show", "--calendar", calendar,
                                "--mass", "s-alberti-magni-episcopi-confessoris-ecclesiae",
                                "--lang", "la", "--format", "json")
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            qualified = {p["name"]: p for p in json.loads(run.stdout)["mass"]["propers"]
                         if p.get("name") in {"Collect", "Secret", "Postcommunion"}}
            self.assertEqual({"Collect", "Secret", "Postcommunion"}, set(qualified))
            for name, proper in qualified.items():
                with self.subTest(calendar=calendar, qualified=name):
                    self.assertTrue(proper.get("text"), name)
                    latin = proper["latin"]
                    self.assertIs(False, latin["withheld"], name)
                    self.assertEqual(
                        ("permitted", "qualified-public-domain"),
                        (latin["publication"]["status"], latin["publication"]["basis"]),
                        name,
                    )
                    self.assertTrue(str(latin["publication"].get("notice") or "").startswith(
                        "Published on a qualified basis"), name)
                    carrier = (latin["text_sha256"], latin["publication"]["source_ids"])
                    self.assertEqual(carriers.setdefault(name, carrier), carrier, name)

    def test_mass_ordinary_machine_surface_contains_only_public_states(self) -> None:
        run = self.run_tool(
            "mass-ordinary",
            "show",
            "--calendar",
            "postconciliar",
            "--format",
            "json",
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        protected = protected_artifact_manifests()
        payload = json.loads(run.stdout)
        # Since 2026-11-24 (79ce1bc506) each element may cite where a reader can
        # consult the Missal. A citation counts only where the register has it.
        findings = public_liturgy_findings(
            payload,
            protected_artifact_identities(protected),
            ellc_identities(),
            "mass-ordinary JSON",
            bibliography={
                key: fields
                for ordinary in payload["ordinary"]
                for key, fields in ordinary_citations(ordinary).items()
            },
        )
        assert_no_findings(
            self,
            findings,
            "mass-ordinary exposes a private witness or rich absence",
        )

    def test_common_direction_cli_exposes_no_source_locator(self) -> None:
        """Fatima keeps its Common choice without exporting its audit trail."""
        invocations = (
            (
                "mass-propers",
                "show",
                "--calendar",
                "postconciliar",
                "--mass",
                "our-lady-fatima",
            ),
            (
                "mass-today",
                "show",
                "--date",
                "2027-05-13",
                "--calendar",
                "postconciliar",
                "--mass",
                "our-lady-fatima",
            ),
        )
        for invocation in invocations:
            with self.subTest(tool=invocation[0]):
                run = self.run_tool(*invocation, "--format", "json")
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                payload = json.loads(run.stdout)
                commons = [
                    row["common_from"]
                    for _, row in walk_json(payload)
                    if row.get("common_from") is not None
                ]
                self.assertTrue(commons, f"{invocation[0]} lost Fatima's Common")
                failures = [
                    finding
                    for index, common in enumerate(commons)
                    for finding in common_from_findings(
                        common, f"{invocation[0]} common_from {index}"
                    )
                ]
                assert_no_findings(
                    self,
                    failures,
                    f"{invocation[0]} exported Common source provenance",
                )


class EllcAssemblyBoundary(unittest.TestCase):
    def run_tool(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(TPT), *arguments],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def source_material(self) -> tuple[set[str], dict[str, str]]:
        source = ellc_source_rows()
        return ellc_identities(), ellc_bodies(source[2]) if source else {}

    def test_ordinary_and_day_cli_withhold_ellc_in_text_and_json(self) -> None:
        """A licensed study witness is not a Roman Missal participation offer."""
        identities, bodies = self.source_material()
        invocations = (
            (
                "mass-ordinary",
                "show",
                "--calendar",
                "postconciliar",
            ),
            (
                "mass-today",
                "show",
                "--date",
                "2027-03-21",
                "--calendar",
                "postconciliar",
                "--ordinary",
            ),
        )
        failures: list[str] = []
        for invocation in invocations:
            label = " ".join(invocation[:2])
            for output_format in ("text", "json"):
                run = self.run_tool(*invocation, "--format", output_format)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                failures.extend(
                    ellc_output_findings(
                        run.stdout, identities, bodies, f"{label} {output_format}"
                    )
                )
        assert_no_findings(
            self,
            failures,
            "ELLC source-study material reached an assembled CLI surface",
        )

    def test_tracked_participation_pdfs_withhold_protected_text(self) -> None:
        """Tracked print evidence and liturgy PDFs obey the same text boundary."""
        pdfs = []
        for path in tracked_files("build/agent-handoffs", "pdf"):
            relative = repository_relative(path)
            parts = set(relative.parts)
            is_handoff_print = (
                relative.parts[0] == "build"
                and relative.suffix.casefold() == ".pdf"
            )
            is_postconciliar_participation = (
                relative.parts[0] == "pdf"
                and "postconciliar" in parts
                and bool(parts & {"ordinary", "propers"})
                and relative.suffix.casefold() == ".pdf"
            )
            if is_handoff_print or is_postconciliar_participation:
                pdfs.append(path)
        if not pdfs:
            return
        executable = shutil.which("pdftotext")
        self.assertIsNotNone(executable, "pdftotext is required for the PDF rights gate")
        protected = protected_artifact_manifests()
        identities = protected_artifact_identities(protected) | ellc_identities()
        unresolved_body_hashes = unresolved_latin_body_hashes()
        self.assertTrue(
            unresolved_body_hashes,
            "the Latin publication inventories yielded no fail-closed body hashes",
        )
        failures: list[str] = []
        for path in pdfs:
            run = subprocess.run(
                [str(executable), str(path), "-"],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            failures.extend(
                protected_text_findings(
                    run.stdout,
                    identities,
                    str(repository_relative(path)),
                    exact_text_fingerprints=unresolved_body_hashes,
                )
            )
        assert_no_findings(
            self,
            failures,
            "protected source material reached a tracked participation PDF",
        )


class RetainedSourceScopeBoundary(unittest.TestCase):
    """Real accepted fixtures and adversarial controls for the two scope seams."""

    def scratch_directory(self):
        scratch = ROOT / ".scratch"
        scratch.mkdir(exist_ok=True)
        return tempfile.TemporaryDirectory(prefix="retained-rights-", dir=scratch)

    def common_i_row(self):
        packs = read_json("structure/sources/index.json")["text_packs"]
        bucket = bucket_name(COMMON_I_PASSAGE, packs["buckets"])
        return read_json(f"{packs['prefix']}{bucket}{packs['suffix']}")[COMMON_I_PASSAGE]

    def test_retained_sixteen_are_source_git_only_not_reader_clearance(self) -> None:
        self.assertEqual(len(RETAINED_SOURCE_FIXTURES), 16)
        reader = source_reader_module()
        for identifier in RETAINED_SOURCE_FIXTURES:
            with self.subTest(artifact=identifier):
                library = source_evidence_library([identifier])
                artifact = library.records[identifier]
                self.assertEqual(source_artifact_findings(artifact.path, artifact.data), [])
                self.assertNotIn(artifact.data["rights_status"], SOURCE_DISTRIBUTABLE_RIGHTS)
                self.assertNotIn(artifact.data["rights_status"], reader.DISTRIBUTABLE_RIGHTS)
                # Even an explicit project-created transcription cannot borrow
                # publication permission from this conditional image controller.
                reading = reader.reading_of(library, {
                    "artifact_id": identifier, "text": "Synthetic project test text."
                })
                self.assertFalse(reading["readable"])
                self.assertEqual(reading["withheld"], "rights")
                self.assertTrue(source_inventory_findings({
                    "language": "la", "artifact_id": identifier,
                    "rights": artifact.data["rights_status"],
                    "text": "Synthetic project test text.",
                }, {identifier}, "retained image is not a reading"))

    def test_retained_metadata_and_conditions_cannot_drift(self) -> None:
        mutations = {
            "id": "artifact.synthetic.modern.permission-only",
            "rights_status": "public-domain",
            "rights_basis": "Unreviewed unrestricted use, without attribution or conditions.",
            "sha256": "0" * 64,
            "path": "src/sources/synthetic.txt",
            "byte_size": 1,
            "provenance": "Unreviewed replacement provider or lineage.",
        }
        for identifier in RETAINED_SOURCE_FIXTURES:
            library = source_evidence_library([identifier])
            artifact = library.records[identifier]
            for field, value in mutations.items():
                with self.subTest(artifact=identifier, field=field):
                    changed = {**artifact.data, field: value}
                    self.assertTrue(source_artifact_findings(artifact.path, changed))
            for status in ("restricted", "unresolved", "legal-exception", "permission"):
                if status == artifact.data["rights_status"]:
                    continue
                with self.subTest(artifact=identifier, status=status):
                    self.assertTrue(source_artifact_findings(
                        artifact.path, {**artifact.data, "rights_status": status}
                    ))
            with self.subTest(artifact=identifier, forged_path=True):
                self.assertTrue(source_artifact_findings(
                    artifact.path.with_name("forged.toml"), artifact.data
                ))

    def test_retained_byte_parent_and_payload_validation_is_live(self) -> None:
        identifier = next(one for one in RETAINED_SOURCE_FIXTURES if ".canon-facsimile-" in one)
        for field, value in (
            ("derived_from", "artifact.synthetic.unreviewed.parent"),
            ("transformation", "Unreviewed recompression"),
        ):
            library = source_evidence_library([identifier])
            artifact = library.records[identifier]
            artifact.data[field] = value
            self.assertTrue(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ))
        library = source_evidence_library([identifier])
        artifact = library.records[identifier]
        library.records[artifact.data["derived_from"]].data["sha256"] = "0" * 64
        self.assertTrue(source_artifact_findings(
            artifact.path, artifact.data, library=library
        ))
        # Change actual bytes only in a scratch mirror, with all accepted
        # metadata/hash/lineage still intact. The owning artifact validator,
        # not a fixture path allow-list, must reject the corruption.
        identifier = next(iter(RETAINED_SOURCE_FIXTURES))
        library = source_evidence_library([identifier])
        with self.scratch_directory() as temporary:
            mirror = Path(temporary)
            owner = source_reader_module().source_library()
            library.records = {
                key: owner.Record(
                    mirror / record.path.relative_to(ROOT),
                    record.record_type, record.record_id, record.data,
                )
                for key, record in library.records.items()
            }
            library.root = mirror
            library.source_root = mirror / "src/sources"
            artifact = library.records[identifier]
            payload = mirror / artifact.data["path"]
            payload.parent.mkdir(parents=True)
            payload.write_bytes(b"Synthetic corrupt retained payload")
            self.assertTrue(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ))
            self.assertTrue(any("sha256 mismatch" in one for one in library.errors))
            # Since 2026-11-02 (84c2f7e041) the reviewed delivery index stands for
            # bytes held outside Git. Without an entry a missing image is refused.
            payload.unlink()
            self.assertTrue(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ))
            self.assertTrue(any("file does not exist" in one for one in library.errors))
            index = mirror / _artifact_store.INDEX_PATH
            index.parent.mkdir(parents=True, exist_ok=True)
            index.write_bytes((ROOT / _artifact_store.INDEX_PATH).read_bytes())
            self.assertEqual(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ), [])
            # The entry excuses absence only, never other bytes or extra files.
            payload.write_bytes(b"Synthetic corrupt retained payload")
            self.assertTrue(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ))
            self.assertTrue(any("sha256 mismatch" in one for one in library.errors))
            payload.unlink()
            extra = payload.parent / "unreviewed.bin"
            extra.write_bytes(b"Synthetic extra bytes")
            self.assertTrue(source_artifact_findings(
                artifact.path, artifact.data, library=library
            ))
            self.assertTrue(any("unreviewed.bin" in one for one in library.errors))
            extra.unlink()
            with self.subTest(real_image=identifier):
                try:
                    held = _artifact_store.resolve(ROOT, artifact.data["path"], fetch=False)
                except FileNotFoundError:
                    self.skipTest("the image is kept outside Git and is not on this machine")
                payload.write_bytes(Path(held).read_bytes())
                self.assertEqual(source_artifact_findings(
                    artifact.path, artifact.data, library=library
                ), [])

    def test_retention_decision_and_outbound_exclusion_are_required(self) -> None:
        group = "tournai1498"
        self.assertTrue(retained_source_evidence_matches(group))
        with self.scratch_directory() as temporary:
            mirror = Path(temporary)
            notice = mirror / "THIRD_PARTY.md"
            notice.write_bytes((ROOT / "THIRD_PARTY.md").read_bytes())
            for name in RETAINED_SOURCE_REVIEWS[group]:
                relative = Path("src/sources/inventories/eucharistic-research-reviews") / name
                target = mirror / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / relative).read_bytes())
            self.assertTrue(retained_source_evidence_matches(group, mirror))
            notice.write_text("Unreviewed cover/photo and unrestricted CC grant.\n")
            self.assertFalse(retained_source_evidence_matches(group, mirror))
            notice.write_bytes((ROOT / "THIRD_PARTY.md").read_bytes())
            target.write_text('{"integration_status": "unreviewed"}\n')
            self.assertFalse(retained_source_evidence_matches(group, mirror))
            target.unlink()
            self.assertFalse(retained_source_evidence_matches(group, mirror))

    def test_modern_permission_and_unsettled_bytes_still_fail_closed(self) -> None:
        with self.scratch_directory() as temporary:
            path = Path(temporary) / "artifact.toml"
            path.write_text('record_type = "artifact"\n')
            (path.parent / "synthetic-modern.txt").write_text("Synthetic modern text.\n")
            for rights in ("permission", "legal-exception", "restricted", "unresolved"):
                with self.subTest(rights=rights):
                    record = {
                        "id": "artifact.synthetic.modern.web-excerpt-no-git",
                        "rights_status": rights, "storage": "tracked",
                        "rights_basis": "Web only; no public-Git or bundled reuse.",
                        "path": str(path.parent / "synthetic-modern.txt"),
                    }
                    findings = source_artifact_findings(path, record)
                    self.assertEqual(len(findings), 3, findings)

    def test_common_i_has_independent_whole_words_and_honest_target(self) -> None:
        row = self.common_i_row()
        identities = protected_artifact_identities(protected_artifact_manifests())
        library = source_evidence_library(COMMON_I_SOURCE_PINS)
        reader = source_reader_module()
        historical = reader.reading_of(
            library, library.records[COMMON_I_HISTORICAL_PASSAGE].data
        )
        self.assertEqual(len(common_i_received_words(historical["text"])), 105)
        self.assertEqual(
            common_i_received_words(row["text"]),
            common_i_received_words(historical["text"]),
        )
        self.assertEqual(
            hashlib.sha256(row["text"].encode("utf-8")).hexdigest(),
            COMMON_I_READER_BODY_SHA256,
        )
        self.assertIn(COMMON_I_TARGET, row["locus"])
        self.assertEqual(identities_in(row, identities), [COMMON_I_TARGET])
        self.assertTrue(common_i_verification_only_provenance(row, identities))
        self.assertEqual(source_inventory_findings(row, identities, "Common I"), [])
        # The received profile must not silently collapse substantive variants.
        self.assertEqual(common_i_received_words("Ǽquum, jústus."), ["aequum", "justus"])
        for left, right in (("justus", "iustus"), ("aequum", "equum"),
                            ("vult", "uult"), ("mysterium", "misterium")):
            self.assertNotEqual(common_i_received_words(left), common_i_received_words(right))

    def test_common_i_row_mutations_cannot_hide_in_locus(self) -> None:
        row = self.common_i_row()
        identities = protected_artifact_identities(protected_artifact_manifests())
        mutations = [
            {"artifact_id": COMMON_I_TARGET},
            {"artifact_id": "artifact.synthetic.forged.controller"},
            {"rights": "unresolved"},
            {"rights": "restricted"},
            {"text": "Synthetic corrupt complete body."},
            {"text": row["text"] + COMMON_I_TARGET},
            {"text": " ".join(row["text"].split()[:-1])},
            {"locus": row["locus"] + " " + COMMON_I_TARGET},
            {"content": "Synthetic additional protected payload."},
            {"id": COMMON_I_HISTORICAL_PASSAGE},
            {"language": "en"},
        ]
        for mutation in mutations:
            with self.subTest(fields=list(mutation)):
                self.assertTrue(source_inventory_findings(
                    {**row, **mutation}, identities, "mutated Common I"
                ))
        self.assertTrue(source_inventory_findings({
            "language": "la", "rights": "project-created",
            "text": "Synthetic unproved independent text.", "locus": COMMON_I_TARGET,
        }, identities, "no registered authority"))

    def test_common_i_authority_and_controller_mutations_fail_closed(self) -> None:
        row = self.common_i_row()
        identities = protected_artifact_identities(protected_artifact_manifests())
        mutations = [
            (COMMON_I_CONTROLLER, "rights_status", "restricted"),
            (COMMON_I_CONTROLLER, "rights_status", "unresolved"),
            (COMMON_I_CONTROLLER, "projected_from", [COMMON_I_TARGET]),
            (COMMON_I_HISTORICAL_CONTROLLER, "rights_status", "restricted"),
            (COMMON_I_HISTORICAL_CONTROLLER, "derived_from", COMMON_I_TARGET),
            (COMMON_I_HISTORICAL_PARENT, "rights_status", "unresolved"),
            (COMMON_I_HISTORICAL_PARENT, "sha256", "0" * 64),
            (COMMON_I_PASSAGE, "artifact_id", COMMON_I_TARGET),
            (COMMON_I_PASSAGE, "physical_line_ranges", [[114, 122]]),
            (COMMON_I_TARGET_PASSAGE, "artifact_id", COMMON_I_HISTORICAL_PARENT),
        ]
        for identifier, field, value in mutations:
            with self.subTest(source=identifier, field=field):
                library = source_evidence_library(COMMON_I_SOURCE_PINS)
                library.records[identifier].data[field] = value
                self.assertTrue(source_inventory_findings(
                    row, identities, "mutated authority", library=library
                ))
        library = source_evidence_library(COMMON_I_SOURCE_PINS)
        del library.records[COMMON_I_HISTORICAL_CONTROLLER]
        self.assertTrue(source_inventory_findings(
            row, identities, "missing historical authority", library=library
        ))

    def test_common_i_corrupt_payloads_are_not_project_clearance(self) -> None:
        row = self.common_i_row()
        identities = protected_artifact_identities(protected_artifact_manifests())
        owner = source_reader_module().source_library()
        for identifier in (COMMON_I_CONTROLLER, COMMON_I_HISTORICAL_CONTROLLER):
            with self.subTest(controller=identifier), self.scratch_directory() as temporary:
                mirror = Path(temporary)
                library = source_evidence_library(COMMON_I_SOURCE_PINS)
                library.records = {
                    key: owner.Record(
                        mirror / record.path.relative_to(ROOT),
                        record.record_type, record.record_id, record.data,
                    )
                    for key, record in library.records.items()
                }
                library.root = mirror
                library.source_root = mirror / "src/sources"
                index = mirror / _artifact_store.INDEX_PATH
                index.parent.mkdir(parents=True, exist_ok=True)
                index.write_bytes((ROOT / _artifact_store.INDEX_PATH).read_bytes())
                for record in library.records.values():
                    if record.record_type == "artifact" and record.data.get("path"):
                        relative = record.data["path"]
                        # Since 2026-11-02 (84c2f7e041) the scan is delivered from
                        # outside Git; both transcriptions are still here.
                        if (not (ROOT / relative).is_file()
                                and _artifact_store.known_external(ROOT, relative)):
                            continue
                        target = mirror / relative
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_bytes((ROOT / relative).read_bytes())
                # The faithful mirror passes, so what follows is the corruption.
                self.assertEqual(source_inventory_findings(
                    row, identities, "faithful mirror", library=library
                ), [])
                target = mirror / library.records[identifier].data["path"]
                # Mutate inside the selected physical lines, not a header or
                # a different reading, while leaving all manifest pins intact.
                lines = target.read_text(encoding="utf-8").split("\n")
                lines[113] = "Synthetic corrupt protected body " + COMMON_I_TARGET
                target.write_text("\n".join(lines), encoding="utf-8")
                self.assertTrue(source_inventory_findings(
                    row, identities, "corrupt source bytes", library=library
                ))


class RightsMutationBoundary(unittest.TestCase):
    """Synthetic leaks prove the gates fail, not merely that today's tree passes."""

    def scratch_directory(self):
        scratch = ROOT / ".scratch"
        scratch.mkdir(exist_ok=True)
        return tempfile.TemporaryDirectory(prefix="rights-mutation-", dir=scratch)

    def test_extracted_text_mutation_detects_identity_and_line_fingerprint(
        self,
    ) -> None:
        identity = "artifact.synthetic.protected-extracted-text"
        identity_failures = protected_text_findings(
            f"metadata names {identity}", {identity}, "synthetic extracted PDF"
        )
        self.assertTrue(
            any("protected witness identity" in one for one in identity_failures),
            identity_failures,
        )
        marker = "PROJECT-CREATED PROTECTED LINE FINGERPRINT MUTATION"
        digest = hashlib.sha256(normalized_words(marker).encode("utf-8")).hexdigest()
        fingerprint_failures = protected_text_findings(
            marker,
            set(),
            "synthetic extracted PDF",
            text_fingerprints=frozenset({digest}),
        )
        self.assertTrue(
            any("protected ELLC text sha256" in one for one in fingerprint_failures),
            fingerprint_failures,
        )
        exact_marker = "PROJECT-CREATED  exact unresolved-body mutation\nline two"
        exact_digest = hashlib.sha256(exact_marker.encode("utf-8")).hexdigest()
        exact_failures = protected_text_findings(
            json.dumps({"latin": exact_marker}),
            set(),
            "synthetic unresolved body JSON",
            path=Path("candidate/browse/structure/propers/roman-1962.json"),
            exact_text_fingerprints=frozenset({exact_digest}),
        )
        self.assertTrue(
            any("protected unresolved body sha256" in one for one in exact_failures),
            exact_failures,
        )

    def test_metadata_free_exact_body_mutation_fails_every_text_boundary(self) -> None:
        marker = "PROJECT-CREATED EXACT QUARANTINE VALUE MUTATION"
        digest = hashlib.sha256(marker.encode("utf-8")).hexdigest()
        fingerprints = frozenset({digest})
        document = {"translations": [{"lang": "en", "text": marker}]}
        public_failures = public_liturgy_findings(
            document,
            set(),
            set(),
            "synthetic metadata-free JSON",
            quarantined_text_fingerprints=fingerprints,
        )
        self.assertTrue(
            any(digest in finding for finding in public_failures), public_failures
        )

        with self.scratch_directory() as temporary:
            root = Path(temporary)
            paths = []
            for name, value in (
                ("surface.json", json.dumps(document)),
                ("surface.txt", marker + "\n"),
                ("surface.html", f"<p>{marker}</p>"),
            ):
                path = root / name
                path.write_text(value, encoding="utf-8")
                paths.append(path)
            download_failures = download_findings(
                paths,
                {},
                set(),
                exact_text_fingerprints=fingerprints,
            )
        for name in ("surface.json", "surface.txt", "surface.html"):
            self.assertTrue(
                any(name in finding and digest in finding for finding in download_failures),
                (name, download_failures),
            )

    def test_nested_rights_withheld_reason_triggers_restricted_metadata_gate(
        self,
    ) -> None:
        identity = "artifact.synthetic.nested-withheld-reason"
        document = {
            "translations": [
                {
                    "target": "Collect",
                    "lang": "en",
                    "reason": {"kind": "rights-withheld"},
                    "source_id": identity,
                }
            ]
        }
        failures = public_liturgy_findings(
            document, {identity}, set(), "synthetic nested withheld reason"
        )
        self.assertTrue(
            any("restricted metadata source_id" in finding for finding in failures),
            failures,
        )

    def test_handoff_archive_mutation_rejects_every_opaque_member(self) -> None:
        with self.scratch_directory() as directory:
            archive_path = Path(directory) / "synthetic-handoff.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("evidence/synthetic.png", b"\x89PNG\x00synthetic")
                archive.writestr("evidence/synthetic.pdf", b"%PDF-synthetic")
            findings = archive_protected_findings(
                archive_path,
                set(),
                pdftotext=None,
            )
        self.assertTrue(
            any(
                "synthetic.png" in one and "not permitted" in one
                for one in findings
            ),
            findings,
        )
        self.assertTrue(
            any(
                "synthetic.pdf" in one and "not permitted" in one
                for one in findings
            ),
            findings,
        )
        self.assertTrue(
            any("pdftotext is unavailable" in one for one in findings),
            findings,
        )

    def test_latin_capability_mutation_rejects_body_and_audit_evidence(self) -> None:
        safe = {
            "requested": "la",
            "status": "withheld",
            "held": False,
            "available": False,
            "complete": False,
            "reason": {"lang": "la", "state": "latin-withheld"},
        }
        self.assertEqual(latin_capability_findings(safe, "synthetic Latin state"), [])
        for field, value in (
            ("text", "PROJECT-CREATED-LATIN-BODY-MUTATION"),
            ("source_id", "edition.synthetic.private-latin"),
            ("artifact_id", "artifact.synthetic.private-latin"),
            ("page", 7),
            ("evidence_sha256", "b" * 64),
        ):
            mutated = dict(safe)
            mutated[field] = value
            findings = latin_capability_findings(
                mutated, f"synthetic Latin {field} mutation"
            )
            self.assertTrue(findings, f"{field} crossed the Latin capability boundary")

    def test_calendar_rubric_mutations_reject_latin_and_provenance(self) -> None:
        identity = "artifact.synthetic.protected-rubric-witness"
        safe = {
            "calendar": "roman-pre-1955",
            "edition": "Synthetic historical rubric fixture",
            "precedence": {
                "latin": "PROJECT-CREATED AUTHORIZED PATH FIXTURE",
                "locus": "Synthetic neutral locus",
                "gloss": "Synthetic neutral gloss",
            },
            "saturday_office": {
                "latin": "PROJECT-CREATED AUTHORIZED PATH FIXTURE",
                "rule": "Synthetic neutral structural rule",
            },
        }
        baselines = {
            "postconciliar": {
                "calendar": "postconciliar",
                "edition": "Synthetic modern rubric fixture",
            },
            "roman-1962": {
                "calendar": "roman-1962",
                "edition": "Synthetic 1962 rubric fixture",
            },
            "roman-pre-1955": safe,
        }
        for calendar, baseline in baselines.items():
            with self.subTest(calendar=calendar, mutation="baseline"):
                self.assertEqual(
                    public_rubric_findings(
                        baseline,
                        calendar,
                        {identity},
                        f"synthetic safe {calendar} rubrics",
                    ),
                    [],
                )
            with self.subTest(calendar=calendar, mutation="latin"):
                extra_latin = json.loads(json.dumps(baseline))
                extra_latin["synthetic_exception"] = {
                    "latin": "PROJECT-CREATED UNAUTHORIZED LATIN PATH MUTATION"
                }
                latin_failures = public_rubric_findings(
                    extra_latin,
                    calendar,
                    {identity},
                    f"synthetic {calendar} Latin rubric mutation",
                )
                self.assertTrue(
                    any(
                        "string-valued latin is not authorized" in one
                        for one in latin_failures
                    ),
                    latin_failures,
                )

        for field, value in (
            ("derived_from", {"publication": "synthetic"}),
            ("artifact_id", identity),
            ("edition_id", "edition.synthetic.protected-rubric-witness"),
            ("source_id", "source.synthetic.protected-rubric-witness"),
            ("witnesses", [{"id": identity}]),
            ("edition", {"id": "edition.synthetic.protected-rubric-witness"}),
        ):
            mutated = json.loads(json.dumps(safe))
            mutated[field] = value
            findings = public_rubric_findings(
                mutated,
                "roman-pre-1955",
                {identity},
                f"synthetic rubric {field} mutation",
            )
            self.assertTrue(
                any(
                    "protected rubric provenance field" in one
                    or "structured edition internals" in one
                    for one in findings
                ),
                f"{field}: {findings}",
            )

        identity_only = json.loads(json.dumps(safe))
        identity_only["precedence"]["gloss"] = identity
        identity_failures = public_rubric_findings(
            identity_only,
            "roman-pre-1955",
            {identity},
            "synthetic protected rubric identity mutation",
        )
        self.assertTrue(
            any("protected witness identity" in one for one in identity_failures),
            identity_failures,
        )

    def test_segment_edition_counts_toward_its_work_with_its_container_rights(
        self,
    ) -> None:
        """A public-domain constituent edition clears its work; others do not."""

        def write(path: Path, body: str) -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(body), encoding="utf-8")

        def edition(root: Path, edition_id: str, work_id: str) -> None:
            write(
                root / "edition.toml",
                f"""\
                schema = 1
                record_type = "edition"
                id = "{edition_id}"
                work_id = "{work_id}"
                """,
            )

        def artifact(root: Path, artifact_id: str, edition_id: str, rights: str) -> None:
            write(
                root / "artifacts" / artifact_id.rsplit(".", 1)[-1] / "artifact.toml",
                f"""\
                schema = 2
                record_type = "artifact"
                id = "{artifact_id}"
                edition_id = "{edition_id}"
                storage = "remote"
                rights_status = "{rights}"
                """,
            )

        def segment(root: Path, edition_id: str, artifact_id: str) -> None:
            write(
                root / "segments" / "complete-work.toml",
                f"""\
                schema = 2
                record_type = "segment"
                id = "segment.{edition_id}.complete-work"
                edition_id = "{edition_id}"
                artifact_id = "{artifact_id}"
                """,
            )

        with self.scratch_directory() as temporary:
            works = Path(temporary) / "works"
            volumes = works / "synthetic" / "volume" / "editions"
            edition(volumes / "open", "edition.synthetic.volume.open", "work.synthetic.volume")
            artifact(
                volumes / "open",
                "artifact.synthetic.volume.open-text",
                "edition.synthetic.volume.open",
                "public-domain",
            )
            edition(volumes / "closed", "edition.synthetic.volume.closed", "work.synthetic.volume")
            artifact(
                volumes / "closed",
                "artifact.synthetic.volume.closed-text",
                "edition.synthetic.volume.closed",
                "restricted",
            )
            for name, container in (
                ("cleared", "artifact.synthetic.volume.open-text"),
                ("closed", "artifact.synthetic.volume.closed-text"),
                ("dangling", "artifact.synthetic.volume.missing"),
            ):
                editions = works / "synthetic" / name / "editions"
                edition(
                    editions / "host",
                    f"edition.synthetic.{name}.host",
                    f"work.synthetic.{name}",
                )
                artifact(
                    editions / "host",
                    f"artifact.synthetic.{name}.host-page",
                    f"edition.synthetic.{name}.host",
                    "restricted",
                )
                edition(
                    editions / "constituent",
                    f"edition.synthetic.{name}.constituent",
                    f"work.synthetic.{name}",
                )
                segment(
                    editions / "constituent",
                    f"edition.synthetic.{name}.constituent",
                    container,
                )
            records = artifact_manifests(works)
            protected = protected_artifact_manifests(works)
            segments = segment_records(works)
            self.assertEqual(len(segments), 3)
            identities = protected_artifact_identities(protected, records, segments)
            without_segments = protected_artifact_identities(protected, records, [])

        self.assertNotIn("work.synthetic.cleared", identities)
        self.assertNotIn("edition.synthetic.cleared.constituent", identities)
        self.assertIn("edition.synthetic.cleared.host", identities)
        self.assertIn("artifact.synthetic.cleared.host-page", identities)
        self.assertIn("work.synthetic.cleared", without_segments)
        for name in ("closed", "dangling"):
            with self.subTest(work=name):
                self.assertIn(f"work.synthetic.{name}", identities)
                self.assertIn(f"edition.synthetic.{name}.constituent", identities)

    def test_manifest_discovery_catches_new_source_and_download_payloads(self) -> None:
        with self.scratch_directory() as temporary:
            base = Path(temporary)
            artifact = (
                base
                / "works"
                / "new-rightsholder"
                / "new-work"
                / "editions"
                / "new-edition"
                / "artifacts"
                / "new-artifact"
            )
            artifact.mkdir(parents=True)
            payload = b"PROJECT-CREATED-PROTECTED-DOWNLOAD-MUTATION"
            digest = hashlib.sha256(payload).hexdigest()
            payload_path = artifact / "payload.pdf"
            payload_path.write_bytes(payload)
            (artifact.parents[1] / "edition.toml").write_text(
                textwrap.dedent(
                    """\
                    schema = 1
                    record_type = "edition"
                    id = "edition.synthetic.new-protected-work"
                    work_id = "work.synthetic.new-protected-work"
                    """
                ),
                encoding="utf-8",
            )
            manifest_path = artifact / "artifact.toml"
            manifest_path.write_text(
                textwrap.dedent(
                    f"""\
                    schema = 2
                    record_type = "artifact"
                    id = "artifact.synthetic.new-protected-work"
                    edition_id = "edition.synthetic.new-protected-work"
                    artifact_type = "publisher-issued-pdf"
                    media_type = "application/pdf"
                    storage = "tracked"
                    rights_status = "unresolved"
                    sha256 = "{digest}"
                    byte_size = {len(payload)}
                    path = "payload.pdf"
                    """
                ),
                encoding="utf-8",
            )
            records = artifact_manifests(base / "works")
            protected = protected_artifact_manifests(base / "works")
            self.assertEqual(len(protected), 1, "the new protected work was not discovered")
            identities = protected_artifact_identities(protected, records)
            self.assertIn("edition.synthetic.new-protected-work", identities)
            self.assertIn("work.synthetic.new-protected-work", identities)
            source_failures = source_artifact_findings(*protected[0])
            self.assertTrue(
                any("storage is not remote" in finding for finding in source_failures),
                source_failures,
            )
            self.assertTrue(
                any("payload path" in finding for finding in source_failures),
                source_failures,
            )
            isolated_storage_failure = source_artifact_findings(
                base / "isolated" / "artifact.toml",
                {"rights_status": "unresolved", "storage": "tracked"},
            )
            self.assertEqual(
                len(isolated_storage_failure),
                1,
                "the storage mutation must fail without help from a path or payload",
            )
            self.assertIn("storage is not remote", isolated_storage_failure[0])

            download = base / "downloads" / "public.pdf"
            download.parent.mkdir()
            download.write_bytes(payload)
            metadata = base / "downloads" / "public.json"
            metadata.write_text(
                json.dumps({"artifact_id": "artifact.synthetic.new-protected-work"}),
                encoding="utf-8",
            )
            download_failures = download_findings(
                [download, metadata], protected_digests(protected), identities
            )
            self.assertTrue(
                any("duplicates protected artifact" in finding for finding in download_failures),
                download_failures,
            )
            self.assertTrue(
                any("exposes protected identity" in finding for finding in download_failures),
                download_failures,
            )

    def test_public_packs_are_opened_and_citations_clear_nothing_else(self) -> None:
        """A gzip pack is read at any depth; a citation excuses only itself."""
        link = missal_bibliography().sources("ordinary", "postconciliar")[
            "ritus-initiales/introitus"
        ][0]
        identity = link["source_id"]
        element = {
            "key": "ritus-initiales/introitus", "missal_witness_links": [dict(link)]
        }
        document = {"schema": "triptych-ordinary-structure/v1",
                    "calendar": "postconciliar", "sections": [{"elements": [element]}]}
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            pack = root / "mass-packs" / "postconciliar" / "000.json.gz"
            pack.parent.mkdir(parents=True)

            def scan(citations=lambda path, value: ordinary_citations(value), **options):
                pack.write_bytes(gzip.compress(json.dumps(document).encode("utf-8")))
                self.assertEqual(public_liturgy_files((root,)), [pack])
                self.assertEqual(public_json(pack), document)
                return download_findings(
                    public_liturgy_files((root,)), {}, {identity},
                    exact_text_fingerprints=options.get("quarantined", frozenset()),
                    citations=citations,
                )

            self.assertEqual(scan(), [])
            self.assertTrue(scan(citations=None), "an unchecked citation was accepted")
            quarantined = frozenset({hashlib.sha256(link["locus"].encode()).hexdigest()})
            self.assertTrue(scan(quarantined=quarantined), "a citation hid quarantined words")
            for field, payload in (("text", identity), (identity, "a key"),
                                   ("publication", {"source_ids": [identity]})):
                element[field] = payload
                self.assertTrue(scan(), field)
                del element[field]
            (root / "unread.txt").write_text("Synthetic\n", encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, "unscanned kind"):
                public_liturgy_files((root,))

    def test_one_reviewed_grant_admits_only_its_own_record_and_file(self) -> None:
        """The Pearse and Hooker grant is not a licence for permission scans."""
        path, record = next(
            (path, record) for path, record in protected_artifact_manifests()
            if record.get("id") == _reviewed_permissions.ARTIFACT_ID
        )
        self.assertEqual(source_artifact_findings(path, record), [])
        for change in (
            {"id": "artifact.synthetic.other-permission"},
            {"rights_basis": "Unreviewed wider use."},
            {"rights_status": "unresolved"},
            {"sha256": "0" * 64},
            {"license": "LicenseRef-Synthetic"},
        ):
            with self.subTest(change=list(change)):
                self.assertTrue(source_artifact_findings(path, {**record, **change}))
        self.assertTrue(source_artifact_findings(path.parent.parent / "artifact.toml", record))
        with tempfile.TemporaryDirectory() as temporary:
            mirror = Path(temporary)
            for relative in (_reviewed_permissions.INVENTORY, Path(record["path"])):
                (mirror / relative).parent.mkdir(parents=True, exist_ok=True)
                (mirror / relative).write_bytes((ROOT / relative).read_bytes())
            manifest = mirror / path.relative_to(ROOT)
            with mock.patch.dict(source_artifact_findings.__globals__, ROOT=mirror):
                self.assertEqual(source_artifact_findings(manifest, record), [])
                extra = manifest.with_name("unreviewed.txt")
                extra.write_text("Synthetic extra text.\n", encoding="utf-8")
                self.assertTrue(source_artifact_findings(manifest, record))
                extra.unlink()
                (mirror / record["path"]).write_text("Synthetic other text.\n", encoding="utf-8")
                self.assertTrue(source_artifact_findings(manifest, record))

    def test_unavailable_storage_cannot_hold_bytes(self) -> None:
        record = {"rights_status": "unresolved", "storage": "unavailable"}
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "artifact.toml"
            self.assertEqual(source_artifact_findings(path, record), [])
            self.assertEqual(
                len(source_artifact_findings(path, {**record, "path": "payload.pdf"})), 1
            )
            (path.parent / "payload.pdf").write_bytes(b"Synthetic")
            self.assertEqual(len(source_artifact_findings(path, record)), 1)

    def test_replacement_english_needs_its_own_basis(self) -> None:
        """A quarantined place cannot be filled by relabelling the same words."""
        document = tomllib.loads(FDLC_INVENTORY.read_text(encoding="utf-8"))
        old = ("ot-15", "main", "Gospel Acclamation", "A", 1)
        study = ("ot-13", "main", "Collect", "all", 1)
        for place in (old, study):
            self.assertEqual(lawful_replacement_findings(document, place), [], place)
        for place, owner, change in (
            (old, 1, {"text": "Synthetic quarantined words."}),
            (old, 1, {"text": "Synthetic  quarantined\nwords."}),
            (old, 1, {"text": " "}),
            (old, 1, {"rights": "permission"}),
            (old, 1, {"rights": "project-created"}),
            (old, 1, {"source_id": f"edition.{ICEL_MARKER}.synthetic"}),
            (old, 0, {"publication_artifact_sha256": "0" * 64}),
            (old, 0, {"publication_artifact_id": PALM_SIMPLE_ARTIFACT_ID}),
            (old, 0, {"publication_passage_id": PALM_SIMPLE_PASSAGE_ID}),
            (study, 1, {"rights": "public-domain"}),
            (study, 0, {"source_latin_passage_id": "passage.synthetic.unknown"}),
            (study, 0, {"source_latin_passage_id": PALM_SIMPLE_PASSAGE_ID}),
        ):
            with self.subTest(place=place[0], change=list(change)):
                rows = english_entries(document, place)[0]
                before = dict(rows[owner])
                rows[owner].update(change)
                self.assertTrue(lawful_replacement_findings(
                    document, place,
                    quarantined=frozenset(text_digests("Synthetic quarantined words.")),
                ))
                rows[owner].clear()
                rows[owner].update(before)
        document["entries"].append(english_entries(document, old)[0][0])
        self.assertTrue(lawful_replacement_findings(document, old), "a second body passed")

    def test_longer_registered_id_is_not_its_protected_prefix(self) -> None:
        protected, other = "work.synthetic.missal", "work.synthetic.missal-1738"
        row = {"language": "la", "rights": "public-domain", "text": "Synthetic.",
               "work_id": other}
        known = frozenset({other})
        self.assertEqual(
            source_inventory_findings(row, {protected}, "prefix", registered=known), []
        )
        for changed, names in (
            (row, frozenset()),
            ({**row, "work_id": protected}, known),
            ({**row, "locus": protected}, known),
            ({**row, "text": f"Synthetic.{protected}"}, known),
        ):
            self.assertTrue(source_inventory_findings(
                changed, {protected}, "prefix", registered=names
            ))

    def test_consultation_cannot_authorize_a_body_or_another_owner(self) -> None:
        authority = postconciliar_quarantine_owner(FDLC_INVENTORY)._MissalBibliography()
        parts = ("structure", "ordinary", "postconciliar.json")
        element = "ritus-initiales/introitus"
        link = authority.sources("ordinary", "postconciliar")[element][0]
        identity = link["source_id"]
        self.assertIn(link["rights_status"], {"restricted", "unresolved"})
        row = {"key": element, "missal_witness_links": [dict(link)]}
        doc = {"schema": "triptych-ordinary-structure/v1", "calendar": "postconciliar",
               "sections": [{"elements": [row]}]}

        def scan(fingerprints=frozenset()):
            return public_liturgy_findings(
                doc, {identity}, set(), "consultation mutation",
                bibliography=authority.metadata(parts, doc),
                quarantined_text_fingerprints=fingerprints,
            )

        self.assertEqual(scan(), [])
        digest = hashlib.sha256(link["locus"].encode()).hexdigest()
        self.assertTrue(any("quarantined English body" in error for error in scan({digest})))
        for field, payload in (("unexpected_field", dict(link)),
                               ("latin", {"publication": {"source_ids": [identity]}})):
            row[field] = payload
            self.assertTrue(any("protected witness identity" in error for error in scan()), field)
            del row[field]
        row["key"] = "another/owner"
        with self.assertRaisesRegex(ValueError, "consultation"):
            scan()
        row["key"] = element
        row["missal_witness_links"][0]["text"] = "Synthetic, unregistered source text"
        with self.assertRaisesRegex(ValueError, "consultation"):
            scan()

    def test_public_projection_mutation_rejects_payload_and_private_metadata(self) -> None:
        identity = "artifact.synthetic.mutated-protected-work"
        leaky = {
            "unavailable_translations": [
                {
                    "target": "Collect",
                    "lang": "en",
                    "state": "rights-restricted",
                    "source_id": identity,
                    "artifact_id": identity,
                    "sha256": "e" * 64,
                    "page": 7,
                    "rights": "permission",
                    "text": "PROJECT-CREATED-PROTECTED-PUBLIC-MUTATION",
                }
            ]
        }
        failures = public_liturgy_findings(
            leaky, {identity}, set(), "synthetic public mutation"
        )
        self.assertTrue(any("protected witness identity" in one for one in failures))
        self.assertTrue(any("exact safe fields" in one for one in failures))
        self.assertTrue(any("rights=permission" in one for one in failures))

        status_only = {"translations": [{"rights_status": "permission"}]}
        status_failures = public_liturgy_findings(
            status_only, set(), set(), "synthetic rights_status mutation"
        )
        self.assertTrue(
            any("rights_status=permission" in one for one in status_failures),
            status_failures,
        )

        mismatch_only = {
            "translations": [
                {"rights": "public-domain", "rights_status": "project-created"}
            ]
        }
        mismatch_failures = public_liturgy_findings(
            mismatch_only, set(), set(), "synthetic rights mismatch mutation"
        )
        self.assertTrue(
            any("rights and rights_status disagree" in one for one in mismatch_failures),
            mismatch_failures,
        )

        safe = {
            "unavailable_translations": [
                {"target": "Collect", "lang": "en", "state": "rights-restricted"}
            ]
        }
        self.assertEqual(
            public_liturgy_findings(safe, {identity}, set(), "synthetic safe state"),
            [],
        )
        for field, value in (
            ("text", "PROJECT-CREATED-PROTECTED-PAYLOAD-ONLY-MUTATION"),
            ("source_id", identity),
            ("artifact_id", identity),
            ("page", 7),
            ("sha256", "a" * 64),
        ):
            mutated = json.loads(json.dumps(safe))
            mutated["unavailable_translations"][0][field] = value
            one_fault = public_liturgy_findings(
                mutated, {identity}, set(), f"synthetic one-fault {field} mutation"
            )
            self.assertTrue(
                any("exact safe fields" in finding for finding in one_fault),
                f"{field}: {one_fault}",
            )

        safe_target = {
            "mass": "synthetic-mass",
            "form_id": "main",
            "proper": "Collect",
            "cycle": "all",
            "occurrence": 1,
            "extent": "body",
        }
        structured = {
            "unavailable_translations": [
                {
                    "target": safe_target,
                    "lang": "en",
                    "state": "rights-restricted",
                }
            ]
        }
        self.assertEqual(
            public_liturgy_findings(
                structured, set(), set(), "synthetic structured safe state"
            ),
            [],
        )
        smuggled = json.loads(json.dumps(structured))
        smuggled["unavailable_translations"][0]["target"]["source_id"] = identity
        smuggled_failures = public_liturgy_findings(
            smuggled, {identity}, set(), "synthetic target smuggling mutation"
        )
        self.assertTrue(
            any("restricted target differs" in one for one in smuggled_failures),
            smuggled_failures,
        )
        bool_occurrence = json.loads(json.dumps(structured))
        bool_occurrence["unavailable_translations"][0]["target"]["occurrence"] = True
        bool_failures = public_liturgy_findings(
            bool_occurrence, set(), set(), "synthetic bool occurrence mutation"
        )
        self.assertTrue(
            any("invalid occurrence" in one for one in bool_failures),
            bool_failures,
        )

    def test_common_projection_mutation_rejects_source_artifact_and_locus(self) -> None:
        leaky = {
            "masses": [
                {
                    "key": "synthetic-common",
                    "common_from": {
                        "scope": "missal-antiphons",
                        "source_id": "edition.synthetic.protected-common",
                        "artifact_id": "artifact.synthetic.protected-common",
                        "locus": "PROJECT-CREATED-PRIVATE-LOCATOR",
                        "options": [{"mass": "commune-demo"}],
                    },
                }
            ]
        }
        failures = public_liturgy_findings(
            leaky,
            {
                "edition.synthetic.protected-common",
                "artifact.synthetic.protected-common",
            },
            set(),
            "synthetic Common mutation",
        )
        self.assertTrue(any("protected witness identity" in one for one in failures))
        self.assertTrue(any("public common_from fields" in one for one in failures))

        safe = {
            "masses": [
                {
                    "key": "synthetic-common",
                    "common_from": {
                        "scope": "missal-antiphons",
                        "options": [
                            {
                                "mass": "commune-demo",
                                "form_id": "form-a",
                                "selection": "Form A",
                            }
                        ],
                    },
                }
            ]
        }
        self.assertEqual(
            public_liturgy_findings(
                safe,
                {"artifact.synthetic.protected-common"},
                set(),
                "synthetic safe Common",
            ),
            [],
        )
        legacy = json.loads(json.dumps(safe))
        legacy["masses"][0]["common_from"]["scope"] = (
            "missal-propers-except-collect"
        )
        legacy_failures = public_liturgy_findings(
            legacy, set(), set(), "synthetic legacy Common scope"
        )
        self.assertTrue(
            any("public common_from scope must be one of" in one
                for one in legacy_failures),
            legacy_failures,
        )

    def test_ordinary_absence_mutation_enforces_neutral_exact_state(self) -> None:
        safe = {
            "absences": [
                {
                    "key": "protected-text",
                    "label": "Target text is withheld",
                    "count": 3,
                    "state": "rights-restricted",
                    "kind": "rights-withheld",
                },
                {
                    "key": "no-exemplar",
                    "label": "No exact exemplar is held",
                    "count": 2,
                    "state": "unavailable",
                    "kind": "no-exemplar",
                },
            ]
        }
        self.assertEqual(
            public_liturgy_findings(safe, set(), set(), "synthetic Ordinary"),
            [],
        )
        leaky = {
            "absences": [
                {
                    "key": "icel-permission",
                    "label": "Target text is withheld",
                    "count": 3,
                    "state": "rights-restricted",
                    "kind": "rights-withheld",
                    "what": "PROJECT-CREATED-PRIVATE-PROVENANCE-MUTATION",
                },
                {
                    "key": "icel-permission",
                    "label": "Target text is withheld",
                    "count": 3,
                    "state": "rights-restricted",
                    "kind": "rights-withheld",
                },
            ]
        }
        failures = public_liturgy_findings(
            leaky, set(), set(), "synthetic leaky Ordinary"
        )
        self.assertTrue(any("exact safe fields" in one for one in failures), failures)
        self.assertTrue(any("key is not neutral" in one for one in failures), failures)
        with_identity = {
            "absences": [{"key": "protected-text", "label": "ICEL permission applies",
                           "count": 3, "state": "rights-restricted",
                           "kind": "rights-withheld"}]
        }
        self.assertTrue(any("reader label is not concise public prose" in one
                            for one in public_liturgy_findings(
                                with_identity, set(), set(), "synthetic labelled Ordinary")))

    def test_source_inventory_mutation_rejects_protected_text_not_metadata(self) -> None:
        identity = "artifact.synthetic.protected-source-mutation"
        metadata_only = {
            "artifact_id": identity,
            "rights": "unresolved",
            "sha256": "d" * 64,
            "lang": "en",
        }
        self.assertEqual(
            source_inventory_findings(metadata_only, {identity}, "metadata-only"),
            [],
        )
        leaky = metadata_only | {"text": "PROJECT-CREATED-PROTECTED-SOURCE-MUTATION"}
        self.assertTrue(
            source_inventory_findings(leaky, {identity}, "leaky source row")
        )

    def test_ellc_source_study_mutation_rejects_flattening_and_lost_notice(self) -> None:
        record = {
            "rights_basis": (
                "English Language Liturgical Consultation (ELLC), "
                "used by permission. www.englishtexts.org"
            ),
            "notes": (
                "Not a liturgical book; this study is not approved and "
                "nothing here may be used for recitation."
            ),
        }
        rows = [
            {
                "element_key": "synthetic",
                "line": "1",
                "text": "PROJECT-CREATED ELLC source-study mutation line one.",
            },
            {
                "element_key": "synthetic",
                "line": "2",
                "text": "PROJECT-CREATED ELLC source-study mutation line two.",
            },
        ]
        self.assertEqual(ellc_source_study_findings(record, rows), [])
        flattened = [
            {
                "element_key": "synthetic",
                "line": "1",
                "text": " ".join(str(row.get("text") or "") for row in rows),
            }
        ]
        failures = ellc_source_study_findings(
            {**record, "rights_basis": "", "acknowledgement": ""}, flattened
        )
        self.assertTrue(any("notice" in one for one in failures), failures)
        self.assertTrue(any("flattened" in one for one in failures), failures)
        bodies = ellc_bodies(rows)
        line_failure = ellc_output_findings(
            rows[0]["text"], set(), bodies, "synthetic ELLC line mutation"
        )
        self.assertTrue(any("sense line" in one for one in line_failure), line_failure)


if __name__ == "__main__":
    unittest.main()
