#!/usr/bin/env python3
"""Land page-read, witness-collated chant texts in the 1962 calendar.

    python3 scripts/latin_backfill/chant_landing.py TABLE BATCH

TABLE is a JSON list, one object per chant slot, written by the collation step:

    section mass form index proper   the slot, `index` counting its own `propers`
    batch                            the landing batch the slot belongs to
    text                             the 1962 wording on one line
    page                             1962 facsimile PDF page the unit begins on
    witnesses  [[name, place], ...]  public-domain layers with the same words
    context    ""                    why a person, not the script, settled a layer
    refs       null | [...]          corrected references, where the words need it

A slot is turned from `scripture` to `mixed`: the citation stays, the Missal's
wording is added.  One batch writes one projection artifact, one passage over it,
one passage over the 1962 facsimile, one ledger row and (where no English is
bound) one typed English gap for each slot.  A slot that already has a text is
an error, so a batch cannot be landed twice.
"""
from __future__ import annotations

import json
import re
import sys
import textwrap
import tomllib
from hashlib import sha256
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _proper_latin  # noqa: E402

DATE = "2026-12-23"
CALENDAR = ROOT / "src/sources/calendars/roman-1962/propers.yaml"
LEDGER = ROOT / "src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml"
ENGLISH = ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml"
WORK = "roman-1962-latin-proper-editorial-projection"
NAME = f"{DATE}-sung-propers"
EDITION = ROOT / f"src/sources/works/triptych/{WORK}/editions/{NAME}"
STEM = f"triptych.{WORK}.editorial-projection-{NAME}"
TARGET_STEM = "catholic-church.missale-romanum.vatican-typica-1962"
TARGET = ROOT / "src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1962"
TARGET_SHA = "648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a"
LASANCE = "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945"
FIRST_COMMON_PAGE = 809  # the Commons restart at a bracketed [1]

WITNESSES = {
    "pustet62": ("artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf",
                 "Pustet Ratisbon 1862", "text-layer line"),
    "mame22": ("artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a",
               "Mame Tours 1922", "artifact PDF p."),
    "desclee89": ("artifact.catholic-church.missale-romanum.1889-tournai-desclee-leo-xiii-recognitum.ia-djvu-ocr-715f57fd",
                  "Desclee Tournai 1889", "text-layer line"),
    "lasance45": ("artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.new-roman-missal-text-80b34759",
                  "Lasance/Walsh, revised 1945", "text-layer line"),
}
TRANSFORMATIONS = [
    "join printed line wraps", "remove stress accents", "expand printed ae/oe ligatures to ae/oe",
    "normalise consonantal i to the calendar's j orthography", "apply the target printing's punctuation",
    "omit marginal numbers and printed scripture citations",
]
RUBRIC = "(Hic genuflectitur)"


def printed(page: int) -> str:
    return f"[{page - FIRST_COMMON_PAGE + 1}]" if page >= FIRST_COMMON_PAGE else str(page - 81)


def q(value: object) -> str:
    return json.dumps(value, ensure_ascii=False)


def fold(text: str, indent: int) -> list[str]:
    return [" " * indent + line for line in textwrap.wrap(text, 76, break_on_hyphens=False, break_long_words=False)]


def places(row: dict) -> str:
    return "; ".join(f"{WITNESSES[n][1]}, {WITNESSES[n][2]} {at}" for n, at in row["witnesses"])


def citations():
    loader = SourceFileLoader("citations", str(ROOT / "tools/citations"))
    module = module_from_spec(spec_from_loader("citations", loader))
    loader.exec_module(module)
    return module


def child(node, key):
    for k, v in node.value:
        if k.value == key:
            return v
    return None


def end_of(lines: list[str], line: int) -> int:
    """The line after a block's last line of content."""
    while line and (not lines[line - 1].strip() or lines[line - 1].lstrip().startswith("#")):
        line -= 1
    return line


def edit_calendar(rows: list[dict]) -> None:
    source = CALENDAR.read_text(encoding="utf-8")
    lines = source.split("\n")
    root = yaml.compose(source, Loader=yaml.CLoader)
    groups = {}
    for section, body in child(root, "sections").value:
        for mass in child(body, "masses").value:
            key = child(mass, "key").value
            for name, owner in [("", mass)] + [(child(f, "name").value, f) for f in getattr(child(mass, "forms"), "value", [])]:
                propers = child(owner, "propers")
                if propers is not None:
                    groups[section.value, key, name] = propers.value
    parse = citations().parse_citation
    edits = []
    for row in rows:
        label = f"{row['mass']}/{row['form']}/{row['proper']}"
        node = groups[row["section"], row["mass"], row["form"]][row["index"]]
        keys = [k.value for k, _ in node.value]
        origin = child(node, "source")
        if child(node, "name").value != row["proper"] or origin.value != "scripture" or "text" in keys or node.flow_style:
            raise SystemExit(f"{label}: not an unlanded scripture proper")
        column = node.value[0][0].start_mark.column
        pad, line = " " * column, origin.start_mark.line
        edits.append((line, line + 1, [lines[line][:origin.start_mark.column] + "mixed"]))
        at = keys.index("verses")
        begin = node.value[at][0].start_mark.line
        stop = node.value[at + 1][0].start_mark.line if at + 1 < len(keys) else node.end_mark.line
        stop = end_of(lines, stop)
        new = lines[begin:stop]
        if row.get("refs"):
            new = [pad + "verses:"]
            for ref in row["refs"]:
                entry = parse(ref)
                new += [f"{pad}- book: {entry['book']}", f"{pad}  ranges:"]
                for span in entry["ranges"]:
                    b, e = span["begin"], span["end"]
                    new += [f"{pad}  - begin: {{chapter: {b['chapter']}, verse: {b['verse']}}}",
                            f"{pad}    end: {{chapter: {e['chapter']}, verse: {e['verse']}}}"]
                new.append(f"{pad}  ref: {entry['ref']}")
        if "notes" not in keys:
            note = (f"Printed p. {printed(row['page'])}; artifact PDF p. {row['page']}. Preexisting material under "
                    f"17 U.S.C. 103(b), corroborated in the public-domain {places(row)}.")
            if row.get("refs"):
                note += (" The references above name the verses whose words are sung, in the Clementine numbering;"
                         " the Missal's printed citation is shorter or numbers them otherwise.")
            new += [pad + "notes: >-"] + fold(note, column + 2)
        body = fold(row["text"], column + 2)
        new += [pad + "text: |"] + body
        row["body"] = "\n".join(x.strip() for x in body) + "\n"
        if RUBRIC in row["text"]:
            if row["text"].count(RUBRIC) != 1:
                raise SystemExit(f"{label}: more than one genuflection")
            offset, flat = row["body"].find("(Hic"), row["body"]
            spoken = flat[offset:offset + len(RUBRIC)]
            if spoken != RUBRIC:
                raise SystemExit(f"{label}: the rubric is broken by a line end; add a fold rule")
            new += [pad + "text_structure:",
                    f"{pad}  text_sha256: \"{_proper_latin.text_sha256(flat)}\"",
                    f"{pad}  checked: \"1962 facsimile artifact PDF p. {row['page']}, read on the page image; the bracketed direction is a rubric.\"",
                    f"{pad}  actions:",
                    f"{pad}  - {{kind: rubric, offset: {offset}, text: \"{RUBRIC}\"}}"]
        edits.append((begin, stop, new))
    for begin, stop, new in sorted(edits, key=lambda e: -e[0]):
        lines[begin:stop] = new
    CALENDAR.write_text("\n".join(lines), encoding="utf-8")


def write(path: Path, *pairs: tuple[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{k} = {q(v)}\n" for k, v in pairs), encoding="utf-8")


def project(rows: list[dict], batch: str) -> dict:
    """Write the batch's artifact and passages; say where each body stands."""
    spans, parts, line = {}, [], 1
    for row in rows:
        if row["body"] not in spans:
            count = row["body"].count("\n")
            spans[row["body"]] = (line, line + count - 1)
            parts.append(row["body"])
            line += count + 1
    data = "\n".join(parts).encode("utf-8")
    digest = sha256(data).hexdigest()
    slug = f"{batch}-{digest[:8]}"
    folder = EDITION / "artifacts" / slug
    folder.mkdir(parents=True)
    (folder / "latin.txt").write_bytes(data)
    used = [n for n in WITNESSES if any(n == w for r in rows for w, _ in r["witnesses"])]
    artifact, edition = f"artifact.{STEM}.{slug}", f"edition.{STEM}"
    pages = sorted({r["page"] for r in rows})
    if not (EDITION / "edition.toml").exists():
        write(EDITION / "edition.toml", ("schema", 1), ("record_type", "edition"), ("id", edition),
              ("work_id", f"work.triptych.{WORK}"),
              ("title", "Sung propers of the 1962 Roman Missal: Introits, Graduals, Alleluias, Tracts, Offertories and Communions"),
              ("language", "la"), ("date", DATE), ("editors", ["Triptych contributors"]),
              ("publication", "Editorial transcription of historical chant texts in registered public-domain printings, collated to the 1962 printed appointments."),
              ("authority", "Triptych editorial transcription"), ("jurisdiction", "United States"))
    write(folder / "artifact.toml", ("schema", 1), ("record_type", "artifact"), ("id", artifact), ("edition_id", edition),
          ("artifact_type", "editorial-projection"), ("media_type", "text/plain; charset=utf-8"), ("storage", "tracked"),
          ("rights_status", "project-created"),
          ("rights_basis", "Every body stands word for word in at least one registered public-domain printing named in projected_from; the 1962 edition adds no word (17 U.S.C. 103(b)). Triptych releases its editorial transcription under CC BY 4.0."),
          ("rights_jurisdiction", "United States"), ("retrieved", DATE), ("sha256", digest), ("byte_size", len(data)),
          ("path", str((folder / "latin.txt").relative_to(ROOT))), ("encoding", "utf-8"), ("indexable", True),
          ("projected_from", [WITNESSES[n][0] for n in used] + [f"artifact.{TARGET_STEM}.cmaa-facsimile-pdf"]),
          ("provenance", f"{len(spans)} chant bodies read on the page images of the 1962 facsimile and collated by script with the text layers of the public-domain printings. The Latin provenance ledger names the page and the witnesses of each."),
          ("transformation", "; ".join(TRANSFORMATIONS) + ". Bodies are divided by one empty line."))
    passage = f"passage.{STEM}.{batch}"
    path = EDITION / "passages" / f"{batch}.toml"
    path.parent.mkdir(exist_ok=True)
    path.write_text("".join(f"{k} = {q(v)}\n" for k, v in (
        ("schema", 1), ("record_type", "passage"), ("id", passage), ("edition_id", edition), ("artifact_id", artifact),
        ("artifact_sha256", digest), ("locus", f"Chant bodies of batch {batch}, one paragraph for each distinct text."),
        ("physical_line_ranges", [[1, line - 2]]), ("states", ["cataloged", "acquired", "inspected", "verified"]),
        ("verified_on", DATE), ("context", "The complete printed wording of each chant, in calendar order. Each ledger row names its own physical lines."))),
        encoding="utf-8")
    target = f"passage.{TARGET_STEM}.sung-propers-{batch}"
    write(TARGET / "passages" / f"sung-propers-{batch}.toml",
          ("schema", 1), ("record_type", "passage"), ("id", target), ("edition_id", f"edition.{TARGET_STEM}"),
          ("artifact_id", f"artifact.{TARGET_STEM}.cmaa-facsimile-pdf"), ("artifact_sha256", TARGET_SHA),
          ("locus", "Sung propers beginning on artifact PDF pp. " + ", ".join(map(str, pages))),
          ("states", ["cataloged", "acquired", "inspected", "verified"]),
          ("context", "The Introits, Graduals, Alleluias, Tracts, Offertories and Communions of this batch in the controlling 1962 typical edition. This is the target transcription witness for wording and pointing; it is not the rights authority for publishing them."),
          ("verified_on", DATE),
          ("notes", "Each chant was read on page images rendered from the exact identified CMAA facsimile. The embedded text layer located the words and gave the first draft; the tokens it damaged were corrected from the image. Marginal numbers and printed citations are apparatus and are not part of the bodies. Publication rights come from the public-domain printings and from 17 U.S.C. 103(b); see src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml."))
    return {"artifact": artifact, "passage": passage, "target": target, "spans": spans}


def ledger_row(key, row: dict, made: dict) -> str:
    first, last = made["spans"][row["body"]]
    lead_id, lead, _ = WITNESSES[row["witnesses"][0][0]]
    names = ", ".join(WITNESSES[n][1] for n, _ in row["witnesses"])
    evidence = (
        "The projection lines reproduce the calendar body exactly. The 1962 reading was established on that edition's page "
        f"image (artifact PDF p. {row['page']}); its text layer only located and drafted the words. ")
    evidence += row["context"] or (
        f"The words were compared by script, in order, with the text layer of each named public-domain printing ({names}): "
        "none is added, dropped or replaced. The page images of those printings were not read for this row.")
    evidence += (" Accents, ligatures, i/j, capitals, pointing, received spellings of one word and the printed length of the "
                 "Gloria Patri cue are not counted as differences.")
    lines = f"line {first}" if first == last else f"lines {first}-{last}"
    values = dict(
        **key.as_dict(), text_sha256=_proper_latin.text_sha256(row["body"]), provenance_status="collated",
        source_id=made["passage"], source_date=f"{DATE} project editorial projection; antecedent {lead}",
        locator=f"editorial-projection artifact physical {lines}; antecedent {places(row)}",
        relationship="editorial-projection-exact-to-target", verification_source_id=made["target"],
        verification_locator=f"printed p. {printed(row['page'])}; artifact PDF p. {row['page']}, where the unit begins",
        transformations=TRANSFORMATIONS, provenance_evidence=evidence,
        provenance_authority="Triptych editorial projection verified by page-image collation against the 1962 target edition",
        provenance_confidence="high", publication_status="permitted", publication_basis="public-domain",
        surfaces=["web", "download", "print", "cli", "corpus-data", "public-git"],
        publication_source_ids=[made["artifact"], lead_id],
        publication_locator=f"{places(row)}; artifact rights_status public-domain",
        publication_evidence=(
            "The wording is preexisting material of the 1962 typical edition under 17 U.S.C. 103(b), which gives a revised "
            f"edition no exclusive right in material it did not contribute. The independent public-domain witness is {lead}. "
            "The position is settled for the repository at src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml, "
            "which requires exactly this pairing of 103(b) with a public-domain witness."))
    return "\n[[entries]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in values.items())


def edit_ledger(rows: list[dict], made: dict, document: dict) -> int:
    """Append the rows, and renumber older rows a new body has moved."""
    owners = list(_proper_latin.body_owners(document))
    bodies = {}
    for row in rows:
        bodies.setdefault((row["mass"], row["form"], row["proper"], row["body"]), []).append(row)
    text = LEDGER.read_text(encoding="utf-8").rstrip("\n") + "\n"
    old = tomllib.loads(text)["entries"]
    by_name = {}
    for entry in old:
        by_name.setdefault((entry["mass"], entry["form"], entry["proper"], entry["course"], entry["cycle"]), []).append(entry)
    moved, added = 0, []
    for key, body, _ in owners:
        found = bodies.get((key.mass, key.form, key.proper, body))
        if found:
            added.append(ledger_row(key, found.pop(0), made))
            continue
        for entry in by_name.get((key.mass, key.form, key.proper, key.course, key.cycle), []):
            if body is not None and entry["text_sha256"] == _proper_latin.text_sha256(body) and entry["occurrence"] != key.occurrence:
                blocks = [m for m in re.finditer(r"\[\[entries\]\]\n(?:(?!\[\[).*\n)*", text)
                          if f'mass = {q(key.mass)}\n' in m[0] and f'proper = {q(key.proper)}\n' in m[0] and entry["text_sha256"] in m[0]]
                if len(blocks) != 1:
                    raise SystemExit(f"{key.label()}: cannot renumber")
                m = blocks[0]
                text = text[:m.start()] + re.sub(r"(?m)^occurrence = \d+$", f"occurrence = {key.occurrence}", m[0]) + text[m.end():]
                moved += 1
    if any(bodies.values()):
        raise SystemExit("a landed body has no owner")
    LEDGER.write_text(text + "".join(added), encoding="utf-8")
    return moved


def edit_english(rows: list[dict], document: dict) -> int:
    """A typed English gap for each slot without a bound English body."""
    text = ENGLISH.read_text(encoding="utf-8").rstrip("\n") + "\n"
    overlay = tomllib.loads(text)
    form_ids = {(m["key"], f["name"]): f.get("id") for s in document["sections"].values() for m in s["masses"] for f in m.get("forms") or []}
    bound = {(e["mass"], e.get("form_id") or form_ids.get((e["mass"], e.get("form"))) or "main", e["proper"], e.get("occurrence", 1))
             for e in overlay["entries"] + overlay.get("untranslated", [])}
    out = []
    for row in rows:
        form = form_ids[row["mass"], row["form"]] if row["form"] else "main"
        if (row["mass"], form, row["proper"], row["occurrence"]) in bound:
            continue
        out.append("\n[[untranslated]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", row["mass"]), ("form_id", form), ("proper", row["proper"]), ("cycle", "all"),
            ("occurrence", row["occurrence"]), ("lang", "en"), ("extent", "body"), ("availability", "unavailable"),
            ("note", "The Missal's own Latin chant landed on " + DATE + ". No English of the whole chant has yet been read on a page and bound here; the hand missal named here is the first book to collate. The reader still shows a Bible's English of the cited verses, under that name.")))
            + f'reason = {{ kind = "witness-gap", source_id = {q(LASANCE)} }}\n')
    ENGLISH.write_text(text + "".join(out), encoding="utf-8")
    return len(out)


def main(table: str, batch: str) -> None:
    rows = [r for r in json.loads(Path(table).read_text(encoding="utf-8")) if r["batch"] == batch]
    if not rows:
        raise SystemExit(f"no rows in batch {batch}")
    for row in rows:
        if not row["witnesses"] or any(n not in WITNESSES for n, _ in row["witnesses"]):
            raise SystemExit(f"{row['mass']}/{row['proper']}: no registered public-domain witness")
    edit_calendar(rows)
    document = yaml.load(CALENDAR.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    made = project(rows, batch)
    moved = edit_ledger(rows, made, document)
    gaps = edit_english(rows, document)
    print(f"{batch}: {len(rows)} slots, {len(made['spans'])} distinct texts, {moved} older rows renumbered, {gaps} English gaps")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
