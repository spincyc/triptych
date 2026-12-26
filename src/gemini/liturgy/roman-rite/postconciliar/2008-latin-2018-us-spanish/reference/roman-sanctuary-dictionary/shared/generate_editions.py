#!/usr/bin/env python3
"""Validador determinista y motor de proyección TeX en cuatro ediciones para el
Diccionario ilustrado del presbiterio romano posconciliar
(Missale Romanum latino de 2008 / Misal Romano en español para los EE. UU. de 2018).

Propietario canónico único:
  - shared/schema/inventory-schema.toml
  - shared/schema/plates-and-editions.toml
  - shared/objects/**/*.toml
  - research/artwork-manifest.toml
  - Láminas compartidas de grafito en el propietario hermano 2008-latin-2011-us-english

Proyecta de forma determinista sin deriva de prosa en:
  - comprehensive/sections/*.tex
  - altar-server/sections/*.tex
  - sacristan/sections/*.tex
  - general-reader/sections/*.tex
  - research/object-inventory.md

Uso:
  python3 .../shared/generate_editions.py --write [--editions comprehensive]
  python3 .../shared/generate_editions.py --check [--editions comprehensive]
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import tomllib
import unicodedata
from pathlib import Path

OWNER = Path(__file__).resolve().parents[1]
ARTWORK_OWNER = OWNER.parents[2] / "2008-latin-2011-us-english/reference/roman-sanctuary-dictionary"
ARTWORK_REPO_REL = "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/roman-sanctuary-dictionary"
SCHEMA_PATH = OWNER / "shared/schema/inventory-schema.toml"
PLATES_PATH = OWNER / "shared/schema/plates-and-editions.toml"
ARTWORK_MANIFEST_PATH = OWNER / "research/artwork-manifest.toml"
OBJECTS_DIR = OWNER / "shared/objects"

ALL_EDITIONS = ("comprehensive", "altar-server", "sacristan", "general-reader")

# Títulos de obras y documentos litúrgicos o canónicos protegidos con \work{...}
# (incluye los títulos oficiales en inglés para evitar falsos positivos de fuga
# de inglés en hojas es-US y las formas largas para no partir títulos compuestos).
WORK_TITLES = (
    "Norms for the Distribution and Reception of Holy Communion under Both Kinds in the Dioceses of the United States of America",
    "Norms for the Distribution and Reception of Holy Communion under Both Kinds",
    "Ordo benedicendi oleum catechumenorum et infirmorum et conficiendi chrisma",
    "De sacra communione et de cultu mysterii eucharistici extra Missam",
    "Guidelines for the Publication of Liturgical Books",
    "General Instruction of the Roman Missal",
    "Institutio Generalis Missalis Romani",
    "Instrucción General del Misal Romano",
    "Ritual de la Sagrada Comunión y del Culto a la Eucaristía fuera de la Misa",
    "Ordenación General del Misal Romano",
    "Ordenación de las Lecturas de la Misa",
    "Ritus Servandus in Celebratione Missae",
    "Rubricae Generales Missalis Romani",
    "Catechismus Catholicae Ecclesiae",
    "Ritual del Bautismo de los Niños",
    "Catecismo de la Iglesia Católica",
    "The Roman Missal, Third Edition",
    "Excerpts from the Roman Missal",
    "De ecclesiasticis officiis",
    "Celebrationis eucharisticae",
    "Código de Derecho Canónico",
    "Ceremonial de los Obispos",
    "Caeremoniale Episcoporum",
    "Redemptionis Sacramentum",
    "Postquam Summus Pontifex",
    "Ordo Baptismi Parvulorum",
    "Ordo benedicendi oleum",
    "Acta Apostolicae Sedis",
    "Eucharisticum Mysterium",
    "Sacrosanctum Concilium",
    "Paschales Solemnitatis",
    "Catequesis mistagógicas",
    "Catequesis mistagógica",
    "Ordo lectionum Missae",
    "Praeparatio ad Missam",
    "Codex Iuris Canonici",
    "Cum Missale Romanum",
    "Pontificale Romanum",
    "Lectionary for Mass",
    "De Benedictionibus",
    "Vulgata Clementina",
    "Rubricae Generales",
    "Immensae caritatis",
    "Ministeria quaedam",
    "Book of the Gospels",
    "La Sagrada Biblia",
    "Patrologia Latina",
    "Codex Rubricarum",
    "Tres abhinc annos",
    "Inter Oecumenici",
    "Summa Theologiae",
    "Liber Officialis",
    "Suma de Teología",
    "Book of the Chair",
    "Rituale Romanum",
    "Ritual Romano",
    "Missale Romanum",
    "Spiritus Domini",
    "Ritus Servandus",
    "Communicationes",
    "Misal Romano",
    "Nova Vulgata",
    "Ordo Missae",
    "Bendicional",
    "Notitiae",
)

# Voces y locuciones latinas breves en línea protegidas con \latin{...}.
# Sensibles a mayúsculas para no tocar voces españolas ni dividir "Corpus Christi".
LATIN_TERMS = (
    "Ordo ad aspergendam aquam benedictam",
    "Tenens manus super oblata extensas",
    "tenens manus super oblata extensas",
    "patina pro Communione fidelium",
    "in persona Christi Capitis",
    "Absoluto Paschae tempore",
    "absoluto Paschae tempore",
    "De benedictione oleorum",
    "Lavabo inter innocentes",
    "Feria V in Coena Domini",
    "Oleum Catechumenorum",
    "Oleum catechumenorum",
    "editio typica tertia",
    "editio typica altera",
    "Praenotanda generalia",
    "Per evangelica dicta",
    "editio typica prima",
    "reimpressio emendata",
    "Ordo ad aspergendam",
    "tabellae secretarum",
    "pro opportunitate",
    "Oleum Infirmorum",
    "Oleum infirmorum",
    "Vigilia Paschalis",
    "armarium oleorum",
    "extensis manibus",
    "Acolythus institutus",
    "Lector institutus",
    "liber Evangeliorum",
    "liber Epistolarum",
    "Missa Chrismatis",
    "Sanctum Chrisma",
    "Quam oblationem",
    "tribus ductibus",
    "duobus ductibus",
    "editio typica",
    "Oleum Sanctum",
    "Altare mobile",
    "Velum calicis",
    "velum calicis",
    "Altare fixum",
    "Pater Noster",
    "Mensa Domini",
    "Supplementum",
    "Asperges me",
    "Hanc igitur",
    "manutergium",
    "Praenotanda",
    "Tertia Pars",
    "Ad Cingulum",
    "Ad Amictum",
    "Ad Casulam",
    "Libera nos",
    "Vidi aquam",
    "recognitio",
    "Ad Stolam",
    "Ad Albam",
    "Episcopus",
    "Ministrans",
    "Presbyter",
    "Diaconus",
    "Sacrista",
    "ampullae",
    "conopeum",
    "Exsultet",
    "navicula",
    "pluviale",
    "Gaudete",
    "Laetare",
    "pyxides",
    "Sanctus",
    "sedilia",
    "urceoli",
    "expedit",
    "ad orientem",
    "abacus",
    "corpus",
    "bursa",
    "clavi",
    "mensa",
    "nodus",
    "pyxis",
    "vimpas",
    "vimpa",
    "CHR",
    "INF",
    "vas",
    "OS",
    "OC",
    "OI",
    "SC",
)

_WORK_SET = frozenset(WORK_TITLES)
_LATIN_SET = frozenset(LATIN_TERMS)
_ALL_INLINE_TERMS = tuple(sorted(_WORK_SET | _LATIN_SET, key=len, reverse=True))
_INLINE_ITALIC_RE = re.compile(
    r"(?P<skip>\\(?:work|latin|textit|PCDTag)\{[^{}]*\}|«[^«»]*»)"
    r"|(?<![^\W\d_])(?P<term>"
    + "|".join(re.escape(t) for t in _ALL_INLINE_TERMS)
    + r")(?![^\W\d_])"
)

QUOTED_SPAN_RE = re.compile(r"«[^«»]*?»|“[^“”]*?”", re.S)

FORBIDDEN_READER_PATTERNS = (
    (r"\(\s*glosa\s*:|\(\s*gloss\s*:", "etiqueta editorial impresa (glosa/gloss)"),
    (r"\beste diccionario\b|\beste estudio\b|\besta gu[ií]a\b|\beste documento\b|\besta publicaci[oó]n\b|\bestas p[aá]ginas\b|\ben estas p[aá]ginas\b", "autonarración editorial"),
    (r"\bmetodol[oó]gicamente\b|\bhemos optado por\b|\bes importante distinguir\b", "jerga metodológica o autonarración"),
    (r"\balfa p[uú]blica\b|\blanzamiento alfa\b|\bpublic-alpha\b|\balpha release\b|\bbounded alpha\b", "estado interno de publicación en prosa de lectura"),
    (r"\bsin inscripciones incrustadas\b|\bsin texto incrustado\b|\bescala de grises de 8 bits\b|\bnormalizado a\b", "jerga interna de generación de imágenes"),
    (r"\bgeometr[ií]a de pliegues\b|\bperfil visual\b|\btestigo negativo\b|\bcorpus de referencia\b", "jerga interna de producción o auditoría"),
    (r"\bGIRM\b|\bEMHC\b|\bCDWDS\b|\bOLM\b|\bCEM\b|\bAAS\b|\bPL\s+[0-9]|\bCCC\s+[0-9]|\bRG\s+[0-9]|\bRS\s+[0-9IVX]", "abreviatura inglesa o sin expandir en prosa es-US"),
)

# Comprobación rápida de formas de vosotros fuera de citas literales «...» / “...”.
VOSOTROS_RE = re.compile(
    r"(?<![^\W\d_])(?:vosotros|vosotras|vuestro|vuestra|vuestros|vuestras|os"
    r"|sois|vais|dais|veis|erais|ibais"
    r"|tomad|estad|bebed|comed|velad|mirad|haced|decid|venid|guardad|orad|servid|seguid|recibid)"
    r"(?![^\W\d_])",
    re.IGNORECASE,
)

DISPOSITION_LABELS = {
    "required": "requerido",
    "provided": "previsto",
    "permitted": "permitido",
    "optional": "opcional",
    "territorial adaptation": "adaptación territorial",
    "local selection": "elección local",
    "customary": "costumbre",
    "superseded": "superado",
    "not applicable": "no aplicable",
    "unresolved": "sin resolver",
}

COUNTERPART_1962_LABELS = {
    "continued": "continuado",
    "renamed": "renombrado",
    "materially changed": "modificado sustancialmente",
    "changed use": "uso modificado",
    "optional": "opcional",
    "superseded": "superado",
    "newly provided": "previsto de nuevo",
    "no established counterpart": "sin equivalente establecido",
}

SCOPE_LABELS = {
    "universal-roman": "Derecho romano universal",
    "territorial-usccb": "Adaptación territorial de la USCCB",
    "diocesan-or-local": "Elección diocesana o local",
    "customary": "Costumbre documentada",
    "historically-superseded": "Forma posconciliar históricamente superada",
}

MINISTER_LABELS = {
    "bishop": "Obispo",
    "priest": "Presbítero",
    "deacon": "Diácono",
    "instituted-acolyte": "Acólito instituido",
    "instituted-lector": "Lector instituido",
    "extraordinary-minister": "Ministro extraordinario de la Sagrada Comunión",
    "altar-server": "Monaguillo",
    "sacristan": "Sacristán",
    "faithful": "Fieles",
    "subdeacon-historical": "Subdiácono (rito latino anterior a 1973)",
}

SERVER_BOUNDARY_LABELS = {
    "handles": "Manejo directo del monaguillo",
    "carries": "Porte en procesión por el monaguillo",
    "presents": "Porte y presentación al celebrante o al diácono",
    "prepares": "Preparación previa o traslado en la Preparación de los dones",
    "moves-only-by-direction": "Traslado solo por indicación del clero o del sacristán",
    "recognizes-only": "Reconocimiento reverente; sin manejo por los monaguillos",
    "clergy-reserved": "Uso exclusivo del clero",
    "superseded-historical": "Forma históricamente superada; ya no se usa",
}

# Objetos cuyo aviso es de seguridad física (\PCDSafety -> "Cuidado y seguridad:")
# en lugar de reverencia litúrgica (\PCDReverence -> "Reverencia y cuidado:").
PHYSICAL_SAFETY_IDS = frozenset({
    "pc-obj-ambo",
    "pc-obj-roman-missal",
    "pc-obj-missal-stand",
    "pc-obj-processional-cross",
    "pc-obj-altar-candles",
    "pc-obj-aspergillum-aspersorium",
    "pc-obj-thurible",
    "pc-obj-alb",
    "pc-obj-cincture",
    "pc-obj-cassock-surplice",
    "pc-obj-cope",
    "pc-obj-humeral-veil",
})

# Hitos legislativos anteriores a 1975 omitidos de las notas de fuentes de
# monaguillos y sacristanes para que esas ediciones citen solo libros vigentes
# incluidos en sus Referencias.
HISTORICAL_LOCUS_PREFIXES = (
    "Inter Oecumenici",
    "Eucharisticum Mysterium",
    "Tres abhinc annos",
    "Ministeria quaedam",
)


def spanish_sort_key(text: str) -> str:
    """Clave de orden alfabético en español (ignora tildes, conserva ñ tras n)."""
    decomposed = unicodedata.normalize("NFD", text.casefold())
    out = []
    i = 0
    while i < len(decomposed):
        ch = decomposed[i]
        if ch == "n" and i + 1 < len(decomposed) and decomposed[i + 1] == "\u0303":
            out.append("n\u0303")
            i += 2
            continue
        if unicodedata.category(ch) != "Mn":
            out.append(ch)
        i += 1
    return "".join(out)


def server_role_label(obj: dict) -> str:
    """Devuelve una etiqueta precisa, sin discordancias de género ni contradicciones del papel del monaguillo."""
    oid = obj["id"]
    if oid == "pc-obj-cope":
        return "Vestidura del clero; asistencia para abrochar o sostener los bordes cuando se indique"
    if oid == "pc-obj-humeral-veil":
        return "Vestidura del clero; colocación y abrochado sobre los hombros del celebrante cuando se indique"
    if oid == "pc-obj-credence-table":
        return "Ordenación previa y servicio desde la credencia"
    if oid in ("pc-obj-altar-cloth", "pc-obj-lectionary"):
        return "Preparación o verificación antes de la Misa"
    boundary = obj["ministers_and_handling"]["server_boundary"]
    if boundary == "clergy-reserved":
        if obj["category"] == "vesture-and-ministry":
            return "Vestidura exclusiva del clero; nunca para monaguillos"
        return "Uso exclusivo del clero"
    return SERVER_BOUNDARY_LABELS[boundary]


def has_latin_typical_headword(lat_raw: str) -> bool:
    cleaned = lat_raw.strip()
    if not cleaned:
        return False
    low = cleaned.casefold()
    if "sin edición típica latina" in low or "no latin typical edition" in low:
        return False
    return True


def _italicize_titles_and_latin(escaped: str) -> str:
    """Envuelve títulos de obras en \\work{...} y voces latinas en línea en \\latin{...}
    en una sola pasada (ordenados de mayor a menor longitud) sin alterar citas «...»
    ni comandos ya envueltos."""
    def _replace(match: re.Match[str]) -> str:
        if match.group("skip") is not None:
            return match.group("skip")
        term = match.group("term")
        if term in _WORK_SET:
            return f"\\work{{{term}}}"
        return f"\\latin{{{term}}}"

    return _INLINE_ITALIC_RE.sub(_replace, escaped)


def tex_escape(text: str, *, italicize: bool = True) -> str:
    """Escapa prosa UTF-8 para pdflatex y conversión web pandoc conservando « y »."""
    out = text.replace("\\", r"\textbackslash{}")
    for ch, rep in (
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
        ("§§", r"\S\S\,"),
        ("§", r"\S\,"),
        ("ª", r"\textordfeminine{}"),
        ("º", r"\textordmasculine{}"),
        ("—", "---"),
        ("–", "--"),
        ("“", "«"),
        ("”", "»"),
        ("‘", "'"),
        ("’", "'"),
    ):
        out = out.replace(ch, rep)
    if italicize:
        return _italicize_titles_and_latin(out)
    return out


def format_ministers(roles: list[str]) -> str:
    return ", ".join(MINISTER_LABELS[r] for r in roles)


def check_reader_prose(field_name: str, text: str, obj_id: str, errors: list[str]) -> None:
    for pattern, label in FORBIDDEN_READER_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            errors.append(f"{obj_id}.{field_name}: prosa no permitida ({label})")
    unquoted = QUOTED_SPAN_RE.sub(" ", text)
    for hit in VOSOTROS_RE.finditer(unquoted):
        word = hit.group(0)
        if word == "OS":
            continue
        if word == "Os" and re.match(r"[\s~.]*\d", unquoted[hit.end():hit.end() + 6]):
            continue
        errors.append(f"{obj_id}.{field_name}: forma de vosotros en prosa es-US ({word!r})")


def load_and_validate() -> tuple[dict, dict, dict, dict[str, dict], list[str]]:
    errors: list[str] = []
    schema = tomllib.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    plates_cfg = tomllib.loads(PLATES_PATH.read_text(encoding="utf-8"))
    art_manifest = tomllib.loads(ARTWORK_MANIFEST_PATH.read_text(encoding="utf-8"))

    enums = schema["controlled_enums"]
    patterns = schema["id_patterns"]
    obj_id_re = re.compile(patterns["object_id"])
    plate_id_re = re.compile(patterns["plate_id"])
    art_id_re = re.compile(patterns["artwork_id"])
    note_key_re = re.compile(patterns["note_key"])

    # Validar el manifiesto de láminas y los PNG compartidos reales en disco
    art_by_id: dict[str, dict] = {}
    for art in art_manifest.get("artworks", []):
        aid = art["id"]
        if not art_id_re.match(aid):
            errors.append(f"artwork-manifest: id de lámina no válido {aid!r}")
        if aid in art_by_id:
            errors.append(f"artwork-manifest: id de lámina duplicado {aid!r}")
        art_by_id[aid] = art
        rel_path = art["normalized"]["path"]
        img_path = ARTWORK_OWNER / rel_path
        if not img_path.is_file():
            errors.append(f"artwork-manifest: falta el PNG compartido {img_path}")
        else:
            actual_sha = hashlib.sha256(img_path.read_bytes()).hexdigest()
            expected_sha = art["normalized"]["sha256"]
            if actual_sha != expected_sha:
                errors.append(
                    f"artwork-manifest: discrepancia sha256 en {rel_path}: {actual_sha} != {expected_sha}"
                )
            actual_bytes = img_path.stat().st_size
            if actual_bytes != art["normalized"]["bytes"]:
                errors.append(f"artwork-manifest: discrepancia de bytes en {rel_path}")

    # Validar plates-and-editions.toml
    plates_by_id: dict[str, dict] = {}
    for plate in plates_cfg.get("plates", []):
        pid = plate["id"]
        if not plate_id_re.match(pid):
            errors.append(f"plates-and-editions: id de lámina no válido {pid!r}")
        if pid in plates_by_id:
            errors.append(f"plates-and-editions: id de lámina duplicado {pid!r}")
        if plate["artwork_id"] not in art_by_id:
            errors.append(f"plates-and-editions: la lámina {pid} referencia un artwork desconocido {plate['artwork_id']!r}")
        check_reader_prose("position_key", plate.get("position_key", ""), pid, errors)
        check_reader_prose("web_alt_description", plate.get("web_alt_description", ""), pid, errors)
        plates_by_id[pid] = plate

    for ed_key, ed_val in plates_cfg.get("editions", {}).items():
        for fname in ("opening_prose", "sanctuary_reading_prose"):
            if ed_val.get(fname):
                check_reader_prose(fname, ed_val[fname], f"editions.{ed_key}", errors)
    for cat_key, intro_text in plates_cfg.get("category_intros", {}).items():
        check_reader_prose(cat_key, intro_text, "category_intros", errors)
    for row in plates_cfg.get("ministry_distinctions", []):
        check_reader_prose("vesture", row.get("vesture", ""), f"ministry.{row.get('minister', '')}", errors)
        check_reader_prose("sanctuary_role", row.get("sanctuary_role", ""), f"ministry.{row.get('minister', '')}", errors)
    for grp in plates_cfg.get("sacristan_checklist", []):
        check_reader_prose("stage", grp.get("stage", ""), "sacristan_checklist", errors)
        for item in grp.get("items", []):
            check_reader_prose("item", item, "sacristan_checklist", errors)
    grc = plates_cfg.get("general_reader_continuity", {})
    if grc.get("opening"):
        check_reader_prose("opening", grc["opening"], "general_reader_continuity", errors)
    for grp in grc.get("groups", []):
        check_reader_prose("summary", grp.get("summary", ""), "general_reader_continuity", errors)
    for row in plates_cfg.get("chronology", []):
        check_reader_prose("act", row.get("act", ""), f"chronology.{row.get('date', '')}", errors)
        check_reader_prose("sanctuary_effect", row.get("sanctuary_effect", ""), f"chronology.{row.get('date', '')}", errors)
    for grp in plates_cfg.get("references", []):
        for entry in grp.get("entries", []):
            check_reader_prose("entry", entry, f"references.{grp.get('heading', '')}", errors)

    # Cargar y validar todos los registros canónicos de objetos en TOML
    obj_files = sorted(OBJECTS_DIR.rglob("*.toml")) if OBJECTS_DIR.is_dir() else []
    if not obj_files:
        errors.append("No se encontraron archivos TOML de objetos canónicos en shared/objects/")
    objects: dict[str, dict] = {}
    seen_notes: set[str] = set()
    allowed_top_keys = {
        "schema_version", "id", "category", "sort_order", "plate_id",
        "composition_plate_ids", "plate_position",
        "preferred_spanish_name", "latin_headword",
        "alternate_spanish_names", "alternate_latin_names", "pronunciation_key",
        "edition_disposition", "identification", "ministers_and_handling",
        "audience_text", "relationships", "symbolism", "counterpart_1962",
        "historical_transition", "audiences", "sources",
    }

    for path in obj_files:
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.relative_to(OWNER)}: error de sintaxis TOML: {exc}")
            continue
        unknown = set(data.keys()) - allowed_top_keys
        if unknown:
            errors.append(f"{path.relative_to(OWNER)}: claves superiores desconocidas {sorted(unknown)}")
        oid = data.get("id", "")
        if not obj_id_re.match(oid):
            errors.append(f"{path.relative_to(OWNER)}: id no válido {oid!r}")
        if oid in objects:
            errors.append(f"{path.relative_to(OWNER)}: id duplicado {oid!r}")
        if data.get("schema_version") != 1:
            errors.append(f"{oid}: schema_version debe ser 1")
        cat = data.get("category", "")
        if cat not in enums["categories"]:
            errors.append(f"{oid}: categoría no válida {cat!r}")

        ed = data.get("edition_disposition", {})
        disp = ed.get("disposition", "")
        if disp not in enums["dispositions"]:
            errors.append(f"{oid}: disposición no válida {disp!r}")
        if ed.get("scope_level") not in enums["scope_levels"]:
            errors.append(f"{oid}: scope_level no válido {ed.get('scope_level')!r}")
        if ed.get("edition_locale") != "2008-latin-2018-us-spanish":
            errors.append(f"{oid}: edition_locale debe ser 2008-latin-2018-us-spanish")

        ht = data.get("historical_transition", {})
        is_sup = bool(ht.get("is_superseded", False))
        if disp == "superseded" or cat == "superseded-postconciliar" or is_sup:
            if not (disp == "superseded" and cat == "superseded-postconciliar" and is_sup):
                errors.append(
                    f"{oid}: las formas superadas deben fijar a la vez disposition='superseded', "
                    "category='superseded-postconciliar' e is_superseded=true"
                )
            for k in ("period_range", "controlling_act", "current_status"):
                if not str(ht.get(k, "")).strip():
                    errors.append(f"{oid}: registro superado sin historical_transition.{k}")
        else:
            pid = data.get("plate_id", "")
            if pid not in plates_by_id:
                errors.append(f"{oid}: objeto vigente referencia un plate_id desconocido {pid!r}")
            if not str(data.get("plate_position", "")).strip():
                errors.append(f"{oid}: objeto vigente sin plate_position")

        mh = data.get("ministers_and_handling", {})
        for r in mh.get("ordinary_ministers", []):
            if r not in enums["ministers"]:
                errors.append(f"{oid}: ordinary_minister no válido {r!r}")
        for r in mh.get("prepares", []):
            if r not in enums["ministers"]:
                errors.append(f"{oid}: rol prepares no válido {r!r}")
        if mh.get("server_boundary") not in enums["server_boundaries"]:
            errors.append(f"{oid}: server_boundary no válido {mh.get('server_boundary')!r}")

        sym = data.get("symbolism", {})
        if sym.get("evidence_class") not in enums["symbolism_evidence_classes"]:
            errors.append(f"{oid}: symbolism.evidence_class no válido {sym.get('evidence_class')!r}")
        if sym.get("has_sourced_symbolism") and not (
            str(sym.get("text", "")).strip() and str(sym.get("attribution", "")).strip()
        ):
            errors.append(f"{oid}: has_sourced_symbolism=true exige text y attribution no vacíos")

        c62 = data.get("counterpart_1962", {})
        if c62.get("relationship") not in enums["counterpart_1962_relationships"]:
            errors.append(f"{oid}: counterpart_1962.relationship no válido {c62.get('relationship')!r}")

        src = data.get("sources", {})
        nkey = src.get("note_key", "")
        if not note_key_re.match(nkey):
            errors.append(f"{oid}: note_key no válida {nkey!r}")
        if nkey in seen_notes:
            errors.append(f"{oid}: note_key duplicada {nkey!r}")
        seen_notes.add(nkey)
        if not src.get("primary_loci"):
            errors.append(f"{oid}: sources.primary_loci vacío")

        ident = data.get("identification", {})
        aud = data.get("audience_text", {})
        for fname, val in (
            ("preferred_spanish_name", data.get("preferred_spanish_name", "")),
            ("identification.summary", ident.get("summary", "")),
            ("identification.appearance", ident.get("appearance", "")),
            ("identification.placement_and_use", ident.get("placement_and_use", "")),
            ("identification.liturgical_colors", ident.get("liturgical_colors", "")),
            ("edition_disposition.territorial_note", ed.get("territorial_note", "")),
            ("ministers_and_handling.server_boundary_summary", mh.get("server_boundary_summary", "")),
            ("ministers_and_handling.safety_warning", mh.get("safety_warning", "")),
            ("ministers_and_handling.server_safety_warning", mh.get("server_safety_warning", "")),
            ("audience_text.altar_server", aud.get("altar_server", "")),
            ("audience_text.sacristan", aud.get("sacristan", "")),
            ("audience_text.general_reader", aud.get("general_reader", "")),
            ("symbolism.text", sym.get("text", "")),
            ("symbolism.attribution", sym.get("attribution", "")),
            ("counterpart_1962.locus_1962", c62.get("locus_1962", "")),
            ("counterpart_1962.comparison", c62.get("comparison", "")),
            ("historical_transition.controlling_act", ht.get("controlling_act", "")),
            ("historical_transition.current_status", ht.get("current_status", "")),
        ):
            if val:
                check_reader_prose(fname, str(val), oid, errors)
        for alt in data.get("alternate_spanish_names", []):
            check_reader_prose("alternate_spanish_names", str(alt), oid, errors)
        for loc in src.get("primary_loci", []):
            check_reader_prose("sources.primary_loci", str(loc), oid, errors)

        objects[oid] = data

    for oid, data in objects.items():
        rels = data.get("relationships", {})
        for field in ("confusable_with", "related_objects"):
            for ref in rels.get(field, []):
                if ref not in objects:
                    errors.append(f"{oid}: relationships.{field} referencia un objeto desconocido {ref!r}")

    return schema, plates_cfg, art_manifest, objects, errors


def render_plate_block(plate: dict, art: dict, hero: bool = False) -> str:
    """Genera una lámina de grafito monocromo en impresión con equivalente textual
    accesible completo en la rama \\else activa en web."""
    rel_img = f"{ARTWORK_REPO_REL}/{art['normalized']['path']}"
    width_opt = (
        "width=0.96\\linewidth,height=4.25in,keepaspectratio"
        if hero
        else "width=0.92\\linewidth,height=3.55in,keepaspectratio"
    )
    lines = [
        f"\\PCDPlateHeader{{{tex_escape(plate['header_label'])}}}{{{tex_escape(plate['scale_notice'], italicize=False)}}}",
        "\\ifdefined\\TriptychPrintEdition",
        "\\begin{center}",
        f"\\includegraphics[{width_opt}]{{{rel_img}}}",
        "\\end{center}",
        f"\\PCDPositionKey{{{tex_escape(plate['position_key'])}}}",
        "\\else",
        f"{tex_escape(plate['web_alt_description'])}",
        "",
        f"\\textbf{{En esta lámina:}} {tex_escape(plate['position_key'])}",
        *(
            [
                "",
                "\\textbf{Láminas ilustradas:} Las diez láminas de grafito monocromo se muestran en la "
                "edición impresa y en la galería interactiva (en inglés) del "
                "\\href{../../../../../../../../library/postconciliar-sanctuary-picture-dictionary.html}"
                "{Diccionario ilustrado del presbiterio posconciliar}.",
            ]
            if hero
            else []
        ),
        "\\fi",
        "",
    ]
    return "\n".join(lines)


def render_color_key(plates_cfg: dict) -> str:
    """Genera el cuadro de colores litúrgicos (IGMR 346 en los Estados Unidos)."""
    rows = []
    for item in plates_cfg["liturgical_colors"]:
        name = tex_escape(item["name"])
        seasons = tex_escape(item["usage"])
        rows.append(f"\\textbf{{{name}}} & {seasons} \\\\")

    return "\n".join([
        "\\subsection*{Colores litúrgicos del rito romano (IGMR 346)}",
        "Como las láminas están dibujadas en grafito monocromo, los colores propios de cada tiempo establecidos en la \\work{Instrucción General del Misal Romano} (n.~346, con las adaptaciones para los Estados Unidos) se indican junto a las vestiduras y los paños correspondientes y se resumen a continuación.",
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.18\\linewidth}>{\\raggedright\\arraybackslash}p{0.76\\linewidth}}",
        "\\toprule",
        "\\textbf{Color} & \\textbf{Ocasiones prescritas (IGMR para los Estados Unidos, n.~346)} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_disposition_key(include_superseded: bool = True, define_acronyms: bool = False) -> str:
    if define_acronyms:
        lead = (
            "Cada entrada lleva entre corchetes una etiqueta que indica su condición normativa según la "
            "\\work{Instrucción General del Misal Romano} (IGMR, 2002/2008) y el "
            "\\work{Misal Romano}, tercera edición, para los Estados Unidos (2018)."
        )
        usccb_phrase = "la Conferencia de Obispos Católicos de los Estados Unidos (USCCB)"
    else:
        lead = (
            "Cada entrada lleva entre corchetes una etiqueta que indica su condición normativa según el "
            "\\work{Missale Romanum} latino de 2008 y el \\work{Misal Romano}, tercera edición, "
            "para los Estados Unidos (2018)."
        )
        usccb_phrase = "la Conferencia de Obispos Católicos de los Estados Unidos"
    sentences = [
        lead,
        "\\PCDTag{requerido} señala un elemento prescrito por el derecho romano universal; \\PCDTag{previsto} identifica uno dispuesto para un rito, ministerio o condición particular.",
        "\\PCDTag{permitido} y \\PCDTag{opcional} indican elecciones lícitas regidas por la rúbrica o el discernimiento del celebrante.",
        f"\\PCDTag{{adaptación territorial}} corresponde a una norma aprobada por {usccb_phrase}, y \\PCDTag{{costumbre}} señala un uso parroquial extendido distinto de una prescripción universal.",
    ]
    if include_superseded:
        sentences.append(
            "La etiqueta \\PCDTag{superado} aparece únicamente en la sección histórica cronológica."
        )
    return "\n".join([
        "\\subsection*{Lectura de las etiquetas normativas}",
        " ".join(sentences),
        "",
    ])


def render_caution_macro(obj: dict, edition: str = "comprehensive") -> str:
    mh = obj["ministers_and_handling"]
    if edition == "altar-server":
        warning = mh.get("server_safety_warning", "").strip() or mh.get("safety_warning", "").strip()
    else:
        warning = mh.get("safety_warning", "").strip()
    if not warning:
        return ""
    macro = "\\PCDSafety" if obj["id"] in PHYSICAL_SAFETY_IDS else "\\PCDReverence"
    return f"{macro}{{{tex_escape(warning)}}}"


def render_object_entry(obj: dict, objects: dict[str, dict], edition: str, edition_obj_ids: set[str]) -> str:
    esp = tex_escape(obj["preferred_spanish_name"])
    lat_raw = obj["latin_headword"]
    has_latin = has_latin_typical_headword(lat_raw)
    ed = obj["edition_disposition"]
    disp = tex_escape(DISPOSITION_LABELS[ed["disposition"]], italicize=False)
    nkey = tex_escape(obj["sources"]["note_key"], italicize=False)
    ident = obj["identification"]
    mh = obj["ministers_and_handling"]
    sym = obj["symbolism"]
    c62 = obj["counterpart_1962"]
    c62_rel = tex_escape(COUNTERPART_1962_LABELS[c62["relationship"]], italicize=False)
    rels = obj["relationships"]
    aud = obj["audience_text"]

    alt_parts = []
    if obj.get("alternate_spanish_names"):
        alt_parts.append("; ".join(tex_escape(x) for x in obj["alternate_spanish_names"]))
    if obj.get("alternate_latin_names"):
        alt_parts.append("; ".join(f"\\textit{{{tex_escape(x, italicize=False)}}}" for x in obj["alternate_latin_names"]))

    conf_names = [
        tex_escape(objects[cid]["preferred_spanish_name"])
        for cid in rels.get("confusable_with", [])
        if cid in edition_obj_ids
    ]

    if has_latin:
        head_line = f"\\PCDEntryHead{{{esp}}}{{{tex_escape(lat_raw, italicize=False)}}}{{{disp}}}{{{nkey}}}"
    else:
        head_line = f"\\PCDEntryHeadPlain{{{esp}}}{{{disp}}}{{{nkey}}}"

    if obj["id"] == "pc-obj-credence-table":
        # Separar del encabezado \subsection anterior para que Pandoc no vincule
        # el identificador de la Credencia al encabezado de la Lámina I.
        lines = [
            "",
            f"{head_line}\\label{{{obj['id']}}}",
        ]
    else:
        lines = [
            f"\\label{{{obj['id']}}}",
            head_line,
        ]
    if alt_parts:
        alt_joined = "; ".join(alt_parts)
        lines.append(f"\\PCDField{{También llamado}}{{{alt_joined}}}")

    pos_line = tex_escape(obj.get("plate_position", ""))
    scope_lbl = SCOPE_LABELS[ed["scope_level"]]
    color_text = ident.get("liturgical_colors", "").strip()
    has_color = bool(color_text) and color_text.casefold() not in (
        "no aplicable.", "no aplicable", "not applicable.", "not applicable"
    )
    caution_line = render_caution_macro(obj, edition)

    if edition == "comprehensive":
        lines.append(f"{tex_escape(ident['summary'])} {tex_escape(ident['appearance'])}")
        lines.append("")
        lines.append(f"\\PCDField{{En la lámina}}{{{pos_line} ({tex_escape(scope_lbl)})}}")
        lines.append(f"\\PCDField{{Colocación y uso}}{{{tex_escape(ident['placement_and_use'])}}}")
        if ed.get("territorial_note"):
            lines.append(f"\\PCDField{{Norma en los Estados Unidos}}{{{tex_escape(ed['territorial_note'])}}}")
        if has_color:
            lines.append(f"\\PCDField{{Color y material}}{{{tex_escape(color_text)}}}")
        lines.append(
            f"\\PCDField{{Ministros y papel del monaguillo}}{{Ministros ordinarios: {tex_escape(format_ministers(mh['ordinary_ministers']))}. "
            f"{tex_escape(server_role_label(obj))}: {tex_escape(mh['server_boundary_summary'])}}}"
        )
        if caution_line:
            lines.append(caution_line)
        if conf_names:
            lines.append(f"\\PCDField{{Distinguir de}}{{{', '.join(conf_names)}}}")
        if sym.get("has_sourced_symbolism"):
            lines.append(f"\\PCDField{{Simbolismo}}{{{tex_escape(sym['text'])}}}")
        lines.append(
            f"\\PCDField{{Equivalente en el Misal Romano de 1962}}{{\\PCDTag{{{c62_rel}}} {tex_escape(c62['comparison'])}}}"
        )

    elif edition == "altar-server":
        lines.append(f"{tex_escape(aud['altar_server'])}")
        lines.append("")
        lines.append(f"\\PCDField{{En la lámina}}{{{pos_line}}}")
        lines.append(
            f"\\PCDField{{Su función}}{{\\textbf{{{tex_escape(server_role_label(obj))}.}} "
            f"(Ministros ordinarios: {tex_escape(format_ministers(mh['ordinary_ministers']))}.)}}"
        )
        if caution_line:
            lines.append(caution_line)
        if conf_names:
            lines.append(f"\\PCDField{{No confundir con}}{{{', '.join(conf_names)}}}")

    elif edition == "sacristan":
        lines.append(f"{tex_escape(aud['sacristan'])}")
        lines.append("")
        lines.append(f"\\PCDField{{En la lámina}}{{{pos_line} ({tex_escape(scope_lbl)})}}")
        if has_color:
            lines.append(f"\\PCDField{{Color y material}}{{{tex_escape(color_text)}}}")
        if ed.get("territorial_note"):
            lines.append(f"\\PCDField{{Norma en los Estados Unidos}}{{{tex_escape(ed['territorial_note'])}}}")
        lines.append(
            f"\\PCDField{{Quién lo prepara y lo usa}}{{Lo prepara: {tex_escape(format_ministers(mh['prepares']))}. "
            f"Lo usa: {tex_escape(format_ministers(mh['ordinary_ministers']))}.}}"
        )
        if caution_line:
            lines.append(caution_line)
        if conf_names:
            lines.append(f"\\PCDField{{Distinguir de}}{{{', '.join(conf_names)}}}")

    elif edition == "general-reader":
        lines.append(f"{tex_escape(aud['general_reader'])}")
        lines.append("")
        lines.append(f"\\PCDField{{En la lámina}}{{{pos_line}}}")
        if sym.get("has_sourced_symbolism"):
            lines.append(f"\\PCDField{{Simbolismo}}{{{tex_escape(sym['text'])}}}")
        lines.append(
            f"\\PCDField{{Relación con el Misal de 1962}}{{\\PCDTag{{{c62_rel}}} {tex_escape(c62['comparison'])}}}"
        )

    lines.append("\\PCDEntryRule")
    lines.append("")
    return "\n".join(lines)


def render_superseded_entry(obj: dict, edition: str = "comprehensive") -> str:
    esp = tex_escape(obj["preferred_spanish_name"])
    lat = tex_escape(obj["latin_headword"], italicize=False)
    ht = obj["historical_transition"]
    nkey = tex_escape(obj["sources"]["note_key"], italicize=False)
    ident = obj["identification"]
    aud = obj["audience_text"]
    sym = obj["symbolism"]
    c62 = obj["counterpart_1962"]
    c62_rel = tex_escape(COUNTERPART_1962_LABELS[c62["relationship"]], italicize=False)

    if edition == "general-reader":
        lines = [
            f"\\label{{{obj['id']}}}",
            f"\\PCDHistHead{{{esp}}}{{{lat}}}{{{tex_escape(ht['period_range'], italicize=False)} --- {tex_escape(ht['controlling_act'])}}}{{{nkey}}}",
            f"{tex_escape(aud['general_reader'])}",
            "",
        ]
        if sym.get("has_sourced_symbolism"):
            lines.append(f"\\PCDField{{Simbolismo}}{{{tex_escape(sym['text'])}}}")
        lines.extend([
            f"\\PCDField{{Antecedente de 1962}}{{\\PCDTag{{{c62_rel}}} {tex_escape(c62['comparison'])}}}",
            "\\PCDEntryRule",
            "",
        ])
        return "\n".join(lines)

    lines = [
        f"\\label{{{obj['id']}}}",
        f"\\PCDHistHead{{{esp}}}{{{lat}}}{{{tex_escape(ht['period_range'], italicize=False)} --- {tex_escape(ht['controlling_act'])}}}{{{nkey}}}",
        f"{tex_escape(ident['summary'])}",
        "",
        f"\\PCDField{{Disciplina vigente (2008/2018)}}{{{tex_escape(ht['current_status'])}}}",
    ]
    if sym.get("has_sourced_symbolism"):
        lines.append(f"\\PCDField{{Simbolismo}}{{{tex_escape(sym['text'])}}}")
    lines.extend([
        f"\\PCDField{{Comparación con 1962}}{{\\PCDTag{{{c62_rel}}} {tex_escape(c62['comparison'])}}}",
        "\\PCDEntryRule",
        "",
    ])
    return "\n".join(lines)


def render_ministry_table(plates_cfg: dict) -> str:
    rows = []
    for row in plates_cfg["ministry_distinctions"]:
        raw_min = row["minister"]
        if " (" in raw_min and raw_min.endswith(")"):
            esp_min, lat_min = raw_min.split(" (", 1)
            min_cell = f"\\textbf{{{tex_escape(esp_min)}}} ({tex_escape(lat_min[:-1])})"
        else:
            min_cell = f"\\textbf{{{tex_escape(raw_min)}}}"
        rows.append(
            f"{min_cell} & {tex_escape(row['vesture'])} & {tex_escape(row['sanctuary_role'])} \\\\"
        )
    return "\n".join([
        "\\subsection*{Ministros distintos en el presbiterio posconciliar}",
        "La \\work{Instrucción General del Misal Romano} distingue los ministros ordenados, los ministerios laicales instituidos, los ministros extraordinarios de la Sagrada Comunión y los monaguillos. Cada oficio lleva su propia vestidura y su papel litúrgico, y ninguno es intercambiable con otro.",
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.20\\linewidth}>{\\raggedright\\arraybackslash}p{0.28\\linewidth}>{\\raggedright\\arraybackslash}p{0.45\\linewidth}}",
        "\\toprule",
        "\\textbf{Ministro} & \\textbf{Vestidura prevista} & \\textbf{Papel en el presbiterio} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_pronunciation_appendix(selected: list[dict]) -> str:
    grouped: dict[str, tuple[str, list[str]]] = {}
    for obj in sorted(
        selected,
        key=lambda o: (
            spanish_sort_key(o["latin_headword"]),
            spanish_sort_key(o["preferred_spanish_name"]),
        ),
    ):
        lat = obj["latin_headword"]
        pron = obj.get("pronunciation_key", "").strip()
        if not pron or not has_latin_typical_headword(lat):
            continue
        esp = obj["preferred_spanish_name"]
        if lat not in grouped:
            grouped[lat] = (pron, [esp])
        elif esp not in grouped[lat][1]:
            grouped[lat][1].append(esp)
    rows = []
    for lat, (pron, esp_names) in grouped.items():
        joined_esp = "; ".join(tex_escape(name) for name in esp_names)
        rows.append(
            f"\\textit{{{tex_escape(lat, italicize=False)}}} & {tex_escape(pron, italicize=False)} & {joined_esp} \\\\"
        )
    return "\n".join([
        "\\section{Pronunciación de términos latinos de uso frecuente}",
        "Pronunciación eclesiástica (romana) para los términos latinos hablados en el presbiterio. "
        "Para hispanohablantes, las cinco vocales (\\textit{a, e, i, o, u}) suenan como en español y los diptongos \\textit{ae} y \\textit{oe} se pronuncian \\textit{e}. "
        "En las consonantes: \\textit{c} antes de \\textit{e, i, ae, oe} suena como \\textit{ch}; \\textit{g} antes de \\textit{e, i, ae, oe} adopta el sonido suave italiano de \\textit{giorno} (representado aquí con \\textit{y} suave); y la doble \\textit{ll} se pronuncia siempre como \\textit{l} o doble \\textit{l} separada (\\textit{l-l}), nunca como la \\textit{ll} española. "
        "Además, \\textit{gn} suena como \\textit{ñ}; \\textit{sc} antes de \\textit{e, i} suena como \\textit{sh}; \\textit{ti} seguido de vocal (salvo tras \\textit{s, t, x}) suena como \\textit{tsi}; \\textit{ch} suena como \\textit{k}; y \\textit{ph} suena como \\textit{f}. "
        "Las sílabas en mayúsculas indican el acento tónico.",
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.28\\linewidth}>{\\raggedright\\arraybackslash}p{0.34\\linewidth}>{\\raggedright\\arraybackslash}p{0.31\\linewidth}}",
        "\\toprule",
        "\\textbf{Término latino} & \\textbf{Pronunciación eclesiástica} & \\textbf{Entrada en español} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_indexes(selected: list[dict], plates_by_id: dict[str, dict]) -> str:
    esp_rows = []
    for obj in sorted(selected, key=lambda o: spanish_sort_key(o["preferred_spanish_name"])):
        pid = obj.get("plate_id", "")
        plabel = plates_by_id[pid]["short_label"] if pid in plates_by_id else "Sección histórica"
        lat_raw = obj["latin_headword"]
        if not has_latin_typical_headword(lat_raw):
            lat_cell = "--- (sin edición típica latina)"
        else:
            lat_cell = f"\\textit{{{tex_escape(lat_raw, italicize=False)}}}"
        esp_rows.append(
            f"{tex_escape(obj['preferred_spanish_name'])} & {lat_cell} & {tex_escape(plabel)} & {tex_escape(obj['sources']['note_key'], italicize=False)} \\\\"
        )
    lat_rows = []
    for obj in sorted(selected, key=lambda o: spanish_sort_key(o["latin_headword"])):
        lat_raw = obj["latin_headword"]
        if not has_latin_typical_headword(lat_raw):
            continue
        pid = obj.get("plate_id", "")
        plabel = plates_by_id[pid]["short_label"] if pid in plates_by_id else "Sección histórica"
        lat_rows.append(
            f"\\textit{{{tex_escape(lat_raw, italicize=False)}}} & {tex_escape(obj['preferred_spanish_name'])} & {tex_escape(plabel)} & {tex_escape(obj['sources']['note_key'], italicize=False)} \\\\"
        )
    return "\n".join([
        "\\section{Índices español--latín y latín--español}",
        "\\subsection*{Español a latín}",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.31\\linewidth}>{\\raggedright\\arraybackslash}p{0.31\\linewidth}>{\\raggedright\\arraybackslash}p{0.23\\linewidth}>{\\raggedright\\arraybackslash}p{0.08\\linewidth}}",
        "\\toprule",
        "\\textbf{Español} & \\textbf{Latín} & \\textbf{Ubicación} & \\textbf{Nota} \\\\",
        "\\midrule",
        "\\endhead",
        *esp_rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
        "\\subsection*{Latín a español}",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.31\\linewidth}>{\\raggedright\\arraybackslash}p{0.31\\linewidth}>{\\raggedright\\arraybackslash}p{0.23\\linewidth}>{\\raggedright\\arraybackslash}p{0.08\\linewidth}}",
        "\\toprule",
        "\\textbf{Latín} & \\textbf{Español} & \\textbf{Ubicación} & \\textbf{Nota} \\\\",
        "\\midrule",
        "\\endhead",
        *lat_rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_chronology_table(plates_cfg: dict) -> str:
    rows = []
    for row in plates_cfg["chronology"]:
        rows.append(
            f"\\textbf{{{tex_escape(row['date'], italicize=False)}}} & {tex_escape(row['act'])} & {tex_escape(row['sanctuary_effect'])} \\\\"
        )
    return "\n".join([
        "\\section{Tabla cronológica de los cambios posconciliares (1963--2021)}",
        "Principales actos promulgados que rigen el mobiliario del presbiterio, los vasos sagrados, los lienzos, los libros, las vestiduras y la distinción de ministerios desde el Concilio Vaticano II hasta el \\work{Misal Romano}, tercera edición, para los Estados Unidos (2018) y las enmiendas de 2018--2021.",
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.15\\linewidth}>{\\raggedright\\arraybackslash}p{0.33\\linewidth}>{\\raggedright\\arraybackslash}p{0.45\\linewidth}}",
        "\\toprule",
        "\\textbf{Fecha} & \\textbf{Acto promulgado o edición} & \\textbf{Efecto en el presbiterio y los objetos} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_keyed_notes(selected: list[dict], include_1962_and_sym: bool = True) -> str:
    rows = []
    for obj in sorted(selected, key=lambda o: o["sources"]["note_key"]):
        nkey = tex_escape(obj["sources"]["note_key"], italicize=False)
        esp = tex_escape(obj["preferred_spanish_name"])
        raw_loci = list(obj["sources"]["primary_loci"])
        if not include_1962_and_sym:
            filtered = [
                loc for loc in raw_loci
                if not any(loc.startswith(pref) for pref in HISTORICAL_LOCUS_PREFIXES)
            ]
            raw_loci = filtered if filtered else raw_loci
        loci = "; ".join(tex_escape(x) for x in raw_loci)
        extra = ""
        if include_1962_and_sym:
            c62_locus = tex_escape(obj["counterpart_1962"]["locus_1962"])
            sym_attr = obj["symbolism"].get("attribution", "").strip()
            if c62_locus:
                extra += f" Equivalente de 1962: {c62_locus}."
            if sym_attr:
                extra += f" Simbolismo: {tex_escape(sym_attr)}."
        rows.append(f"\\textbf{{{nkey}}} & \\textbf{{{esp}}} & {loci}.{extra} \\\\")

    if include_1962_and_sym:
        intro = "Cada clave entre corchetes en las entradas remite a las fuentes litúrgicas normativas, los equivalentes del \\work{Misal Romano} de 1962 y las fuentes de simbolismo reunidas a continuación."
        col_hdr = "Fuentes normativas, comparación con 1962 y simbolismo"
    else:
        intro = "Cada clave entre corchetes en las entradas remite a las fuentes litúrgicas y canónicas posconciliares vigentes reunidas a continuación."
        col_hdr = "Fuentes litúrgicas y canónicas normativas"

    return "\n".join([
        "\\section{Notas de fuentes por clave}",
        intro,
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.08\\linewidth}>{\\raggedright\\arraybackslash}p{0.24\\linewidth}>{\\raggedright\\arraybackslash}p{0.61\\linewidth}}",
        "\\toprule",
        f"\\textbf{{Clave}} & \\textbf{{Entrada}} & \\textbf{{{col_hdr}}} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_scope_and_references(
    plates_cfg: dict,
    edition_key: str,
    edition_meta: dict,
    current_count: int,
    superseded_count: int,
) -> str:
    refs_blocks = []
    for group in plates_cfg["references"]:
        if edition_key not in group.get("editions", []):
            continue
        refs_blocks.append(f"\\subsection*{{{tex_escape(group['heading'])}}}")
        refs_blocks.append("\\begin{itemize}")
        for entry in group["entries"]:
            refs_blocks.append(f"\\item {tex_escape(entry)}")
        refs_blocks.append("\\end{itemize}")

    ed_noun = tex_escape(edition_meta["edition_noun"])
    ed_art = edition_meta.get("edition_article", "La")
    ed_de_art = edition_meta.get("edition_de_article", "de la")
    if superseded_count > 0:
        coverage_para = (
            f"\\textbf{{Cobertura y límites.}} {ed_art} {ed_noun} documenta {current_count} piezas principales del mobiliario, "
            f"vasos sagrados, lienzos, libros litúrgicos, utensilios de servicio y vestiduras de la Misa y sus ritos conexos, "
            f"junto con {superseded_count} disposiciones posconciliares históricamente superadas. "
            "Quedan fuera las insignias episcopales y pontificias (mitra, báculo pastoral, cruz pectoral, anillo, solideo, gremial y bugía). "
            "Tampoco se incluyen el aparato propio del Triduo Pascual (cirio pascual, brasero del fuego nuevo y velo de la cruz del Viernes Santo), "
            "el palio fúnebre, el catafalco ni los ritos de dedicación y ordenación."
        )
        c62_sentence = (
            "Las formas propias del \\work{Missale Romanum} de 1962 figuran únicamente en campos explícitos de comparación y en las notas de fuentes por clave, "
            "nunca como normas posconciliares."
        )
        scripture_sentence = (
            " Todas las citas bíblicas literales en español siguen el texto de dominio público de Félix Torres Amat "
            "(\\work{La Sagrada Biblia}, Barcelona: Montaner y Simón, 1883--1884), "
            "cotejado con el texto latino de la \\work{Vulgata Clementina}. "
            "No es un texto litúrgico oficial del Leccionario. "
            "La numeración de los salmos sigue la Vulgata (empleada por Torres Amat), acompañada entre paréntesis por la numeración hebrea moderna "
            "(por ejemplo, Sal 115, 4 (116, 13)). "
            "En Sal 38 (39) y Sal 50 (51), la Vulgata y Torres Amat numeran el título como primer versículo "
            "---igual que el texto masorético hebreo y la \\work{Nova Vulgata}---, "
            "frente a biblias o leccionarios que no numeran el encabezamiento."
        )
    else:
        coverage_para = (
            f"\\textbf{{Cobertura y límites.}} {ed_art} {ed_noun} documenta {current_count} piezas principales del mobiliario, "
            "vasos sagrados, lienzos, libros litúrgicos, utensilios de servicio y vestiduras para el servicio parroquial activo. "
            "Las formas posconciliares históricamente superadas y las comparaciones completas con el \\work{Misal Romano} de 1962 "
            "se reúnen aparte en la edición de referencia completa. "
            "Quedan fuera las insignias episcopales y pontificias (mitra, báculo pastoral, cruz pectoral, anillo, solideo, gremial y bugía). "
            "Tampoco se incluyen el aparato propio del Triduo Pascual (cirio pascual, brasero del fuego nuevo y velo de la cruz del Viernes Santo), "
            "el palio fúnebre, el catafalco ni los ritos de dedicación y ordenación."
        )
        c62_sentence = (
            "Las comparaciones detalladas con el \\work{Misal Romano} de 1962 y las formas posconciliares históricamente superadas figuran en "
            "la edición de referencia completa; las normas de 1962 nunca se importan aquí como disciplina posconciliar."
        )
        scripture_sentence = ""

    return "\n".join([
        "\\section{Alcance, edición y precisiones}",
        f"\\textbf{{Edición normativa y jurisdicción.}} Las entradas {ed_de_art} {ed_noun} exponen el rito romano según el \\work{{Missale Romanum}}, \\latin{{editio typica tertia}} (2002; \\latin{{reimpressio emendata}}, 2008), y su \\work{{Institutio Generalis Missalis Romani}} (IGMR). "
        "Incorporan el \\work{Misal Romano}, tercera edición, aprobado para las diócesis de los Estados Unidos de América y confirmado por la Congregación para el Culto Divino y la Disciplina de los Sacramentos el 1 de julio de 2016 (Prot.~n.~170/14). "
        "Ese misal reúne el texto base conjunto de la Conferencia de Obispos Católicos de los Estados Unidos (USCCB) y la Conferencia del Episcopado Mexicano (2014) con las adaptaciones propias de la USCCB (2017). "
        "Entró en uso facultativo en Pentecostés de 2018 y pasó a ser obligatorio desde el Primer Domingo de Adviento, 2 de diciembre de 2018. "
        "Completan este marco la traducción estadounidense de la \\work{Instrucción General del Misal Romano} (USCCB, 2019), con sus adaptaciones confirmadas en 2010/2011 y las enmiendas de 2021 (Prot.~n.~228/20 y Prot.~n.~394/21 del 22 de octubre de 2021). "
        "Se atienden asimismo el Leccionario mexicano empleado en los Estados Unidos y la reforma del c.~230 \\S\\,1 del \\work{Código de Derecho Canónico} (\\work{Spiritus Domini}, 10 de enero de 2021). "
        "Las normas constan al 26 de diciembre de 2026.",
        "",
        coverage_para,
        "",
        "\\textbf{Derecho universal, adaptación territorial y costumbre.} Cada entrada distingue el derecho universal de la edición típica latina "
        "---incluidas las decisiones confiadas al obispo diocesano, como la ubicación del sagrario (IGMR 315)--- "
        "de las opciones locales y la costumbre parroquial documentada. "
        "Se identifican por separado las adaptaciones aprobadas para los Estados Unidos: altares fijos de madera maciza (IGMR 301), manteles inferiores festivos (IGMR 304), "
        "materiales de los vasos sagrados (IGMR 329) y vestimenta de los ministros laicos (IGMR 339). "
        "A estas se suman la Comunión bajo las dos especies (IGMR 283 y las Normas de la USCCB correspondientes) y los colores litúrgicos para exequias y ocasiones solemnes (IGMR 346e y 346h). "
        f"{c62_sentence}",
        "",
        "\\textbf{Ilustraciones, traducciones, derechos y autoridad.} Las diez láminas son ilustraciones originales de grafito monocromo sobre fondo blanco creadas por Triptych; no se reproducen escaneos, fotografías ni ilustraciones protegidas de terceros. "
        "La prosa en español expone el derecho litúrgico sin reproducir literalmente textos protegidos del \\work{Misal Romano} (USCCB y Conferencia del Episcopado Mexicano, 2014/2017), del Leccionario mexicano ni de la \\work{Instrucción General del Misal Romano} (USCCB, 2019)."
        f"{scripture_sentence} "
        "El \\work{Misal Romano} aprobado y las directivas diocesanas siguen siendo el derecho litúrgico vigente; las obras de consulta y preparación de Triptych carecen de autoridad oficial, litúrgica o magisterial.",
        "",
        "\\phantomsection",
        "\\section*{Referencias}",
        "\\addcontentsline{toc}{section}{Referencias}",
        *refs_blocks,
        "",
    ])


def render_server_quick_table(current_objs: list[dict]) -> str:
    rows = []
    for obj in current_objs:
        mh = obj["ministers_and_handling"]
        rows.append(
            f"\\textbf{{{tex_escape(obj['preferred_spanish_name'])}}} & {tex_escape(server_role_label(obj))} & {tex_escape(mh['server_boundary_summary'])} \\\\"
        )
    return "\n".join([
        "\\section{Cuadro de consulta rápida para monaguillos}",
        "Cuadro panorámico de los cuarenta objetos del presbiterio que indica qué prepara, porta o presenta el monaguillo y qué corresponde exclusivamente al clero o a los ministros instituidos.",
        "",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.23\\linewidth}>{\\raggedright\\arraybackslash}p{0.27\\linewidth}>{\\raggedright\\arraybackslash}p{0.43\\linewidth}}",
        "\\toprule",
        "\\textbf{Objeto} & \\textbf{Su función} & \\textbf{De un vistazo} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_sacristan_checklist(plates_cfg: dict) -> str:
    blocks = [
        "\\section{Lista de preparación de la sacristía por momento litúrgico}",
        "Guía práctica de preparación paso a paso conforme a la \\work{Instrucción General del Misal Romano} (nn.~117--119, 304--316, 327--349) y las adaptaciones para las diócesis de los Estados Unidos.",
        "",
    ]
    for group in plates_cfg["sacristan_checklist"]:
        blocks.append(f"\\subsection*{{{tex_escape(group['stage'])}}}")
        blocks.append("\\begin{itemize}")
        for item in group["items"]:
            blocks.append(f"\\item {tex_escape(item)}")
        blocks.append("\\end{itemize}")
    blocks.append("")
    return "\n".join(blocks)


def render_general_reader_continuity(plates_cfg: dict) -> str:
    grc = plates_cfg["general_reader_continuity"]
    rows = []
    for grp in grc["groups"]:
        rows.append(
            f"\\textbf{{{tex_escape(grp['label'])}}} & {tex_escape(grp['items'])} & {tex_escape(grp['summary'])} \\\\"
        )
    return "\n".join([
        tex_escape(grc["opening"]),
        "",
        "\\subsection*{Continuidad y cambio de un vistazo}",
        "{\\footnotesize\\begin{longtable}{>{\\raggedright\\arraybackslash}p{0.19\\linewidth}>{\\raggedright\\arraybackslash}p{0.31\\linewidth}>{\\raggedright\\arraybackslash}p{0.43\\linewidth}}",
        "\\toprule",
        "\\textbf{Relación} & \\textbf{Objetos del presbiterio} & \\textbf{Cómo se sitúa el presbiterio posconciliar ante 1962} \\\\",
        "\\midrule",
        "\\endhead",
        *rows,
        "\\bottomrule",
        "\\end{longtable}}",
        "",
    ])


def render_object_inventory_md(objects: dict[str, dict], plates_by_id: dict[str, dict]) -> str:
    ordered = sorted(objects.values(), key=lambda o: (o["sort_order"], o["id"]))
    current = [o for o in ordered if not o["historical_transition"].get("is_superseded")]
    superseded = [o for o in ordered if o["historical_transition"].get("is_superseded")]
    lines = [
        "# Inventario canónico de objetos",
        "",
        "> Derivado mecánicamente de `shared/objects/**/*.toml` mediante `shared/generate_editions.py`.",
        "> No editar a mano esta tabla; actualizar los registros TOML canónicos y volver a ejecutar `--write`.",
        "",
        "- **Edición-región declarada:** `2008-latin-2018-us-spanish` (*Missale Romanum* 2002/2008 + *Misal Romano, tercera edición* para los EE. UU., 2018)",
        "- **Fecha de vigencia:** 2026-12-26",
        f"- **Total de registros canónicos:** {len(ordered)} ({len(current)} objetos vigentes del presbiterio posconciliar + {len(superseded)} formas posconciliares históricamente superadas)",
        "",
        "## Objetos vigentes del presbiterio posconciliar",
        "",
        "| ID | Español | Latín | Categoría | Condición | Límite del monaguillo | Equivalente 1962 | Lámina | Nota |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for o in current:
        pl = plates_by_id[o["plate_id"]]["short_label"]
        lat_raw = o["latin_headword"]
        lat_md = "— (sin edición típica latina)" if not has_latin_typical_headword(lat_raw) else f"*{lat_raw}*"
        lines.append(
            f"| `{o['id']}` | {o['preferred_spanish_name']} | {lat_md} | `{o['category']}` | "
            f"`{o['edition_disposition']['disposition']}` | `{o['ministers_and_handling']['server_boundary']}` | "
            f"`{o['counterpart_1962']['relationship']}` | {pl} | {o['sources']['note_key']} |"
        )
    lines += [
        "",
        "## Formas posconciliares históricamente superadas (separación cronológica)",
        "",
        "| ID | Forma | Latín | Período | Acto normativo | Condición | Nota |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for o in superseded:
        ht = o["historical_transition"]
        lines.append(
            f"| `{o['id']}` | {o['preferred_spanish_name']} | *{o['latin_headword']}* | "
            f"{ht['period_range']} | {ht['controlling_act']} | `{o['edition_disposition']['disposition']}` | {o['sources']['note_key']} |"
        )
    lines.append("")
    return "\n".join(lines)


def build_outputs(
    plates_cfg: dict,
    art_manifest: dict,
    objects: dict[str, dict],
    selected_editions: tuple[str, ...],
) -> dict[Path, str]:
    plates_by_id = {p["id"]: p for p in plates_cfg["plates"]}
    art_by_id = {a["id"]: a for a in art_manifest["artworks"]}
    ordered = sorted(objects.values(), key=lambda o: (o["sort_order"], o["id"]))
    current_all = [o for o in ordered if not o["historical_transition"].get("is_superseded")]
    superseded_all = [o for o in ordered if o["historical_transition"].get("is_superseded")]

    # Agrupación exacta por lámina para que CADA objeto vigente aparezca directamente bajo su lámina.
    plate1_ids = ["pc-obj-credence-table", "pc-obj-altar-candles"]
    plate2_ids = ["pc-obj-altar", "pc-obj-ambo", "pc-obj-presidential-chair", "pc-obj-tabernacle", "pc-obj-sanctuary-lamp"]
    plate3_ids = ["pc-obj-chalice", "pc-obj-paten", "pc-obj-ciborium", "pc-obj-pyx", "pc-obj-communion-cup", "pc-obj-flagon"]
    plate4_ids = ["pc-obj-altar-cloth", "pc-obj-corporal", "pc-obj-purificator", "pc-obj-pall", "pc-obj-lavabo-towel"]
    plate5_ids = ["pc-obj-roman-missal", "pc-obj-lectionary", "pc-obj-book-of-the-gospels", "pc-obj-book-of-the-chair", "pc-obj-missal-stand"]
    plate6_ids = ["pc-obj-cruets", "pc-obj-processional-cross", "pc-obj-sanctuary-bells", "pc-obj-aspergillum-aspersorium"]
    plate7_ids = ["pc-obj-thurible", "pc-obj-incense-boat"]
    plate8_ids = ["pc-obj-alb", "pc-obj-cincture", "pc-obj-amice", "pc-obj-stole", "pc-obj-chasuble", "pc-obj-dalmatic"]
    plate9_ids = ["pc-obj-cassock-surplice", "pc-obj-cope", "pc-obj-humeral-veil"]
    plate10_ids = ["pc-obj-holy-oils-stocks", "pc-obj-baptismal-font"]

    all_grouped = (
        plate1_ids + plate2_ids + plate3_ids + plate4_ids + plate5_ids
        + plate6_ids + plate7_ids + plate8_ids + plate9_ids + plate10_ids
    )
    expected_current_ids = {o["id"] for o in current_all}
    if len(all_grouped) != len(set(all_grouped)) or set(all_grouped) != expected_current_ids:
        raise ValueError("Desajuste de agrupación de láminas frente al conjunto de objetos vigentes")

    def objs_by_ids(ids: list[str], edition_key: str) -> list[dict]:
        return [objects[i] for i in ids if objects[i]["audiences"].get(edition_key, False)]

    outputs: dict[Path, str] = {}
    outputs[OWNER / "research/object-inventory.md"] = render_object_inventory_md(objects, plates_by_id)

    # ------------------------------------------------------------------
    # 1. EDICIÓN DE REFERENCIA COMPLETA
    # ------------------------------------------------------------------
    if "comprehensive" in selected_editions:
        comp_dir = OWNER / "comprehensive/sections"
        comp_meta = plates_cfg["editions"]["comprehensive"]
        comp_ids = {o["id"] for o in ordered if o["audiences"].get("comprehensive", False)}

        outputs[comp_dir / "00-clave-y-presbiterio.tex"] = "\n".join([
            "\\section{El presbiterio romano posconciliar}",
            tex_escape(comp_meta["opening_prose"]),
            "",
            render_plate_block(plates_by_id["pc-plt-01-sanctuary"], art_by_id["pc-art-01-sanctuary-composition"], hero=True),
            tex_escape(comp_meta["sanctuary_reading_prose"]),
            "",
            render_disposition_key(include_superseded=True),
            render_color_key(plates_cfg),
            "\\subsection{Credencia y cirios del altar (Lámina I)}",
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate1_ids, "comprehensive")],
        ])

        outputs[comp_dir / "10-mobiliario-del-presbiterio.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Mobiliario principal del presbiterio}",
            tex_escape(plates_cfg["category_intros"]["sanctuary-furnishings"]),
            "",
            render_plate_block(plates_by_id["pc-plt-02-furnishings"], art_by_id["pc-art-02-altar-ambo-chair"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate2_ids, "comprehensive")],
        ])

        outputs[comp_dir / "20-vasos-sagrados.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vasos sagrados y vasos para la Comunión}",
            tex_escape(plates_cfg["category_intros"]["sacred-vessels"]),
            "",
            render_plate_block(plates_by_id["pc-plt-03-vessels"], art_by_id["pc-art-03-sacred-vessels"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate3_ids, "comprehensive")],
        ])

        outputs[comp_dir / "30-lienzos-del-altar.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Lienzos del altar y de los vasos}",
            tex_escape(plates_cfg["category_intros"]["linens"]),
            "",
            render_plate_block(plates_by_id["pc-plt-04-linens"], art_by_id["pc-art-04-white-linens"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate4_ids, "comprehensive")],
        ])

        outputs[comp_dir / "40-libros-liturgicos.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Libros litúrgicos y atriles}",
            tex_escape(plates_cfg["category_intros"]["liturgical-books"]),
            "",
            render_plate_block(plates_by_id["pc-plt-05-books"], art_by_id["pc-art-05-liturgical-books"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate5_ids, "comprehensive")],
        ])

        outputs[comp_dir / "50-servicio-e-incienso.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Utensilios de servicio e incienso}",
            tex_escape(plates_cfg["category_intros"]["service-and-incense"]),
            "",
            render_plate_block(plates_by_id["pc-plt-06-service"], art_by_id["pc-art-06-service-cruets-bells"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate6_ids, "comprehensive")],
            "\\clearpage",
            "\\subsection{Utensilios para el incienso}",
            render_plate_block(plates_by_id["pc-plt-07-incense"], art_by_id["pc-art-07-incense-set"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate7_ids, "comprehensive")],
        ])

        outputs[comp_dir / "60-vestiduras-y-ministerios.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vestiduras y distinción de ministerios}",
            tex_escape(plates_cfg["category_intros"]["vesture-and-ministry"]),
            "",
            render_ministry_table(plates_cfg),
            "\\clearpage",
            "\\subsection{Vestiduras de los ministros ordenados en la Misa}",
            render_plate_block(plates_by_id["pc-plt-08-vesture-ordained"], art_by_id["pc-art-08-priest-deacon-vesture"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate8_ids, "comprehensive")],
            "\\clearpage",
            "\\subsection{Hábito coral y vestiduras ceremoniales solemnes}",
            render_plate_block(plates_by_id["pc-plt-09-vesture-choir-solemn"], art_by_id["pc-art-09-black-cassock-surplice-cope"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate9_ids, "comprehensive")],
        ])

        outputs[comp_dir / "70-comunion-y-ritos-conexos.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Comunión bajo las dos especies, santos óleos y pila bautismal}",
            tex_escape(plates_cfg["category_intros"]["sacramental-adjacent"]),
            "",
            render_plate_block(plates_by_id["pc-plt-10-communion-sacramental"], art_by_id["pc-art-10-communion-triduum-vessels"]),
            *[render_object_entry(o, objects, "comprehensive", comp_ids) for o in objs_by_ids(plate10_ids, "comprehensive")],
        ])

        outputs[comp_dir / "80-formas-posconciliares-superadas.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Formas posconciliares históricamente superadas (1967--2011)}",
            tex_escape(plates_cfg["category_intros"]["superseded-postconciliar"]),
            "",
            *[render_superseded_entry(o, "comprehensive") for o in superseded_all],
        ])

        outputs[comp_dir / "90-pronunciacion-e-indices.tex"] = "\n".join([
            "\\clearpage",
            render_pronunciation_appendix(ordered),
            "\\clearpage",
            render_indexes(ordered, plates_by_id),
        ])

        outputs[comp_dir / "95-cronologia-y-notas.tex"] = "\n".join([
            "\\clearpage",
            render_chronology_table(plates_cfg),
            "\\clearpage",
            render_keyed_notes(ordered, include_1962_and_sym=True),
        ])

        outputs[comp_dir / "98-alcance-y-referencias.tex"] = "\n".join([
            "\\clearpage",
            render_scope_and_references(plates_cfg, "comprehensive", comp_meta, len(current_all), len(superseded_all)),
        ])

    # ------------------------------------------------------------------
    # 2. DICCIONARIO VISUAL PARA MONAGUILLOS
    # ------------------------------------------------------------------
    if "altar-server" in selected_editions:
        srv_dir = OWNER / "altar-server/sections"
        srv_meta = plates_cfg["editions"]["altar-server"]
        srv_objs = [o for o in current_all if o["audiences"].get("altar_server", False)]
        srv_ids = {o["id"] for o in srv_objs}

        outputs[srv_dir / "00-clave-y-presbiterio-monaguillo.tex"] = "\n".join([
            "\\section{El servicio en el presbiterio posconciliar}",
            tex_escape(srv_meta["opening_prose"]),
            "",
            render_plate_block(plates_by_id["pc-plt-01-sanctuary"], art_by_id["pc-art-01-sanctuary-composition"], hero=True),
            "\\subsection*{Servir con reverencia junto al clero}",
            "Alrededor del altar los monaguillos permanecen cerca de vasos, libros y vestiduras reservados al sacerdote, al diácono o al acólito instituido. "
            "Cada entrada indica si el monaguillo prepara, porta o presenta el objeto, si lo mueve solo cuando se lo piden o si lo reconoce con serena reverencia sin tocarlo.",
            "",
            render_disposition_key(include_superseded=False, define_acronyms=True),
            "\\subsection{Credencia y cirios del altar (Lámina I)}",
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate1_ids, "altar_server")],
        ])

        outputs[srv_dir / "10-mobiliario-del-presbiterio.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Mobiliario principal del presbiterio}",
            render_plate_block(plates_by_id["pc-plt-02-furnishings"], art_by_id["pc-art-02-altar-ambo-chair"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate2_ids, "altar_server")],
        ])

        outputs[srv_dir / "20-vasos-y-lienzos.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vasos sagrados y lienzos del altar}",
            "\\subsection{Vasos sagrados y vasos para la Comunión}",
            render_plate_block(plates_by_id["pc-plt-03-vessels"], art_by_id["pc-art-03-sacred-vessels"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate3_ids, "altar_server")],
            "\\clearpage",
            "\\subsection{Lienzos del altar y de los vasos}",
            render_plate_block(plates_by_id["pc-plt-04-linens"], art_by_id["pc-art-04-white-linens"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate4_ids, "altar_server")],
        ])

        outputs[srv_dir / "30-libros-servicio-e-incienso.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Libros litúrgicos, utensilios de servicio e incienso}",
            "\\subsection{Libros litúrgicos y atriles}",
            render_plate_block(plates_by_id["pc-plt-05-books"], art_by_id["pc-art-05-liturgical-books"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate5_ids, "altar_server")],
            "\\clearpage",
            "\\subsection{Utensilios procesionales y de servicio}",
            render_plate_block(plates_by_id["pc-plt-06-service"], art_by_id["pc-art-06-service-cruets-bells"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate6_ids, "altar_server")],
            "\\clearpage",
            "\\subsection{Incensario, carbón y naveta}",
            render_plate_block(plates_by_id["pc-plt-07-incense"], art_by_id["pc-art-07-incense-set"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate7_ids, "altar_server")],
        ])

        outputs[srv_dir / "40-vestiduras-y-ministros.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Ministros, vestiduras y ritos sacramentales}",
            render_ministry_table(plates_cfg),
            "\\clearpage",
            "\\subsection{Vestiduras de los ministros ordenados en la Misa}",
            render_plate_block(plates_by_id["pc-plt-08-vesture-ordained"], art_by_id["pc-art-08-priest-deacon-vesture"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate8_ids, "altar_server")],
            "\\clearpage",
            "\\subsection{Hábito coral y vestiduras ceremoniales solemnes}",
            render_plate_block(plates_by_id["pc-plt-09-vesture-choir-solemn"], art_by_id["pc-art-09-black-cassock-surplice-cope"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate9_ids, "altar_server")],
            "\\clearpage",
            "\\subsection{Comunión bajo las dos especies, santos óleos y pila bautismal}",
            render_plate_block(plates_by_id["pc-plt-10-communion-sacramental"], art_by_id["pc-art-10-communion-triduum-vessels"]),
            *[render_object_entry(o, objects, "altar-server", srv_ids) for o in objs_by_ids(plate10_ids, "altar_server")],
        ])

        outputs[srv_dir / "90-aparato.tex"] = "\n".join([
            "\\clearpage",
            render_server_quick_table(srv_objs),
            "\\clearpage",
            render_pronunciation_appendix(srv_objs),
            "\\clearpage",
            render_indexes(srv_objs, plates_by_id),
            "\\clearpage",
            render_keyed_notes(srv_objs, include_1962_and_sym=False),
            "\\clearpage",
            render_scope_and_references(plates_cfg, "altar-server", srv_meta, len(srv_objs), 0),
        ])

    # ------------------------------------------------------------------
    # 3. DICCIONARIO VISUAL PARA SACRISTANES
    # ------------------------------------------------------------------
    if "sacristan" in selected_editions:
        sac_dir = OWNER / "sacristan/sections"
        sac_meta = plates_cfg["editions"]["sacristan"]
        sac_objs = [o for o in current_all if o["audiences"].get("sacristan", False)]
        sac_ids = {o["id"] for o in sac_objs}

        outputs[sac_dir / "00-clave-y-presbiterio-sacristan.tex"] = "\n".join([
            "\\section{Preparación y mobiliario del presbiterio}",
            tex_escape(sac_meta["opening_prose"]),
            "",
            render_plate_block(plates_by_id["pc-plt-01-sanctuary"], art_by_id["pc-art-01-sanctuary-composition"], hero=True),
            render_disposition_key(include_superseded=False),
            render_color_key(plates_cfg),
            "\\subsection{Credencia y cirios del altar (Lámina I)}",
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate1_ids, "sacristan")],
            "\\clearpage",
            "\\section{Mobiliario principal del presbiterio}",
            render_plate_block(plates_by_id["pc-plt-02-furnishings"], art_by_id["pc-art-02-altar-ambo-chair"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate2_ids, "sacristan")],
        ])

        outputs[sac_dir / "10-vasos-y-comunion.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vasos sagrados, disposición de la Comunión y ritos sacramentales}",
            "\\subsection{Vasos sagrados y vasos para la Comunión}",
            render_plate_block(plates_by_id["pc-plt-03-vessels"], art_by_id["pc-art-03-sacred-vessels"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate3_ids, "sacristan")],
            "\\clearpage",
            "\\subsection{Comunión bajo las dos especies, santos óleos y pila bautismal}",
            render_plate_block(plates_by_id["pc-plt-10-communion-sacramental"], art_by_id["pc-art-10-communion-triduum-vessels"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate10_ids, "sacristan")],
        ])

        outputs[sac_dir / "20-lienzos-y-libros.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Lienzos del altar y libros litúrgicos}",
            "\\subsection{Lienzos del altar y de los vasos}",
            render_plate_block(plates_by_id["pc-plt-04-linens"], art_by_id["pc-art-04-white-linens"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate4_ids, "sacristan")],
            "\\clearpage",
            "\\subsection{Libros litúrgicos y atriles}",
            render_plate_block(plates_by_id["pc-plt-05-books"], art_by_id["pc-art-05-liturgical-books"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate5_ids, "sacristan")],
        ])

        outputs[sac_dir / "30-servicio-incienso-y-vestiduras.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Utensilios de servicio, incienso y preparación de vestiduras}",
            "\\subsection{Utensilios procesionales y de servicio}",
            render_plate_block(plates_by_id["pc-plt-06-service"], art_by_id["pc-art-06-service-cruets-bells"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate6_ids, "sacristan")],
            "\\clearpage",
            "\\subsection{Utensilios para el incienso}",
            render_plate_block(plates_by_id["pc-plt-07-incense"], art_by_id["pc-art-07-incense-set"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate7_ids, "sacristan")],
            "\\clearpage",
            "\\subsection{Vestiduras de los ministros ordenados en la Misa}",
            render_plate_block(plates_by_id["pc-plt-08-vesture-ordained"], art_by_id["pc-art-08-priest-deacon-vesture"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate8_ids, "sacristan")],
            "\\clearpage",
            "\\subsection{Hábito coral y vestiduras ceremoniales solemnes}",
            render_plate_block(plates_by_id["pc-plt-09-vesture-choir-solemn"], art_by_id["pc-art-09-black-cassock-surplice-cope"]),
            *[render_object_entry(o, objects, "sacristan", sac_ids) for o in objs_by_ids(plate9_ids, "sacristan")],
        ])

        outputs[sac_dir / "90-aparato.tex"] = "\n".join([
            "\\clearpage",
            render_sacristan_checklist(plates_cfg),
            "\\clearpage",
            render_pronunciation_appendix(sac_objs),
            "\\clearpage",
            render_indexes(sac_objs, plates_by_id),
            "\\clearpage",
            render_keyed_notes(sac_objs, include_1962_and_sym=False),
            "\\clearpage",
            render_scope_and_references(plates_cfg, "sacristan", sac_meta, len(sac_objs), 0),
        ])

    # ------------------------------------------------------------------
    # 4. DICCIONARIO VISUAL PARA EL LECTOR GENERAL
    # ------------------------------------------------------------------
    if "general-reader" in selected_editions:
        gen_dir = OWNER / "general-reader/sections"
        gen_meta = plates_cfg["editions"]["general-reader"]
        gen_objs = [o for o in current_all if o["audiences"].get("general_reader", False)]
        gen_ids = {o["id"] for o in ordered if o["audiences"].get("general_reader", False)}

        outputs[gen_dir / "00-presbiterio-y-mobiliario.tex"] = "\n".join([
            "\\section{Dentro del presbiterio romano posconciliar}",
            tex_escape(gen_meta["opening_prose"]),
            "",
            render_plate_block(plates_by_id["pc-plt-01-sanctuary"], art_by_id["pc-art-01-sanctuary-composition"], hero=True),
            render_disposition_key(include_superseded=True, define_acronyms=True),
            render_color_key(plates_cfg),
            "\\subsection{Credencia y cirios del altar (Lámina I)}",
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate1_ids, "general_reader")],
            "\\clearpage",
            "\\section{Mobiliario principal del presbiterio}",
            render_plate_block(plates_by_id["pc-plt-02-furnishings"], art_by_id["pc-art-02-altar-ambo-chair"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate2_ids, "general_reader")],
        ])

        outputs[gen_dir / "10-vasos-y-lienzos.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vasos sagrados y lienzos del altar}",
            "\\subsection{Vasos sagrados y vasos para la Comunión}",
            render_plate_block(plates_by_id["pc-plt-03-vessels"], art_by_id["pc-art-03-sacred-vessels"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate3_ids, "general_reader")],
            "\\clearpage",
            "\\subsection{Lienzos del altar y de los vasos}",
            render_plate_block(plates_by_id["pc-plt-04-linens"], art_by_id["pc-art-04-white-linens"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate4_ids, "general_reader")],
        ])

        outputs[gen_dir / "20-libros-servicio-e-incienso.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Libros, utensilios procesionales e incienso}",
            "\\subsection{Libros litúrgicos y atriles}",
            render_plate_block(plates_by_id["pc-plt-05-books"], art_by_id["pc-art-05-liturgical-books"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate5_ids, "general_reader")],
            "\\clearpage",
            "\\subsection{Utensilios procesionales y de servicio}",
            render_plate_block(plates_by_id["pc-plt-06-service"], art_by_id["pc-art-06-service-cruets-bells"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate6_ids, "general_reader")],
            "\\clearpage",
            "\\subsection{Utensilios para el incienso}",
            render_plate_block(plates_by_id["pc-plt-07-incense"], art_by_id["pc-art-07-incense-set"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate7_ids, "general_reader")],
        ])

        outputs[gen_dir / "30-vestiduras-y-comunion.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Vestiduras, ministerios y ritos sacramentales}",
            "\\subsection{Vestiduras de los ministros ordenados en la Misa}",
            render_plate_block(plates_by_id["pc-plt-08-vesture-ordained"], art_by_id["pc-art-08-priest-deacon-vesture"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate8_ids, "general_reader")],
            "\\clearpage",
            "\\subsection{Hábito coral y vestiduras ceremoniales solemnes}",
            render_plate_block(plates_by_id["pc-plt-09-vesture-choir-solemn"], art_by_id["pc-art-09-black-cassock-surplice-cope"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate9_ids, "general_reader")],
            "\\clearpage",
            "\\subsection{Comunión bajo las dos especies, santos óleos y pila bautismal}",
            render_plate_block(plates_by_id["pc-plt-10-communion-sacramental"], art_by_id["pc-art-10-communion-triduum-vessels"]),
            *[render_object_entry(o, objects, "general-reader", gen_ids) for o in objs_by_ids(plate10_ids, "general_reader")],
        ])

        outputs[gen_dir / "40-continuidad-posconciliar.tex"] = "\n".join([
            "\\clearpage",
            "\\section{Continuidad con el Misal de 1962 y desarrollos posconciliares}",
            render_general_reader_continuity(plates_cfg),
            "\\subsection*{Formas posconciliares históricamente superadas (1967--2011)}",
            *[render_superseded_entry(o, "general-reader") for o in superseded_all],
        ])

        outputs[gen_dir / "90-aparato.tex"] = "\n".join([
            "\\clearpage",
            render_pronunciation_appendix(gen_objs + superseded_all),
            "\\clearpage",
            render_indexes(gen_objs + superseded_all, plates_by_id),
            "\\clearpage",
            render_keyed_notes(gen_objs + superseded_all, include_1962_and_sym=True),
            "\\clearpage",
            render_scope_and_references(plates_cfg, "general-reader", gen_meta, len(gen_objs), len(superseded_all)),
        ])

    return outputs


def resolve_editions(raw_editions: str | None) -> tuple[str, ...]:
    if raw_editions is None:
        present = tuple(ed for ed in ALL_EDITIONS if (OWNER / ed / "publication.toml").is_file())
        if not present:
            raise ValueError("No se encontró ninguna hoja con publication.toml; indique --editions explícitamente")
        return present
    chosen: list[str] = []
    for part in raw_editions.split(","):
        ed = part.strip()
        if not ed:
            continue
        if ed not in ALL_EDITIONS:
            raise ValueError(f"Edición desconocida {ed!r}; opciones válidas: {', '.join(ALL_EDITIONS)}")
        if ed not in chosen:
            chosen.append(ed)
    if not chosen:
        raise ValueError("--editions no contiene ninguna edición válida")
    return tuple(chosen)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Valida registros canónicos TOML del presbiterio y proyecta ediciones del diccionario en español."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--write",
        action="store_true",
        help="Valida los registros canónicos y escribe las secciones generadas y el inventario.",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="Valida los registros canónicos y verifica cero deriva en los archivos generados.",
    )
    parser.add_argument(
        "--editions",
        default=None,
        help="Lista separada por comas de ediciones a generar/comprobar (por defecto, las hojas presentes con publication.toml).",
    )
    args = parser.parse_args(argv)

    try:
        selected_editions = resolve_editions(args.editions)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    _, plates_cfg, art_manifest, objects, errors = load_and_validate()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    outputs = build_outputs(plates_cfg, art_manifest, objects, selected_editions)

    if args.write:
        for path, content in sorted(outputs.items()):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        current = sum(1 for o in objects.values() if not o["historical_transition"].get("is_superseded"))
        sup = len(objects) - current
        print(
            f"Generados {len(outputs)} archivos para {', '.join(selected_editions)} a partir de "
            f"{len(objects)} registros canónicos ({current} vigentes + {sup} superados) y "
            f"{len(art_manifest['artworks'])} láminas verificadas."
        )
        return 0

    drift = []
    for path, expected in sorted(outputs.items()):
        if not path.is_file():
            drift.append(f"FALTA: {path.relative_to(OWNER)}")
        elif path.read_text(encoding="utf-8") != expected:
            drift.append(f"DERIVA: {path.relative_to(OWNER)}")
    if drift:
        for d in drift:
            print(f"ERROR: {d}", file=sys.stderr)
        return 1

    current = sum(1 for o in objects.values() if not o["historical_transition"].get("is_superseded"))
    sup = len(objects) - current
    print(
        f"OK: {len(objects)} registros canónicos ({current} vigentes + {sup} superados), "
        f"{len(art_manifest['artworks'])} láminas monocromas verificadas, "
        f"{len(outputs)} archivos generados sincronizados ({', '.join(selected_editions)})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
