#!/usr/bin/env python3
"""Land page-read Lasance/Walsh English for the sung propers of the 1962 calendar.

    python3 scripts/latin_backfill/chant_english.py READINGS BATCH

READINGS is a JSON list, one object per distinct Latin chant:

    slots    [[mass, form id, proper, occurrence], ...]  every appointment with that Latin
    latin    the 1962 Latin the English was compared with, as the calendar holds it
    english  the whole English as printed, read on the page image, on one line
    pdf      [first, last]       artifact PDF pages of the 1946 printing
    printed  [first, last]       the numbers printed on those pages
    notes    [sentence, ...]     where book and 1962 Missal differ, or a corrected slip
    refused  "sentence"          in place of `english`: read, and not the same chant

One batch writes one transcription artifact, one page passage for each place read,
one publication passage for each slot, and one ledger entry in place of the slot's
typed gap.  A refused chant keeps its gap, with the reason.  A slot whose Latin is
no longer the Latin compared, or which has no typed gap, stops the run before
anything is written.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from hashlib import sha256
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chant_landing import CALENDAR, DATE, ENGLISH, ROOT, _proper_latin, q, write  # noqa: E402

STEM = "francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945-printing-1946"
EDITION = f"edition.{STEM}"
FOLDER = ROOT / "src/sources/works/francis-xavier-lasance/the-new-roman-missal/editions/1946-benziger-revised-1945"
SCAN = f"artifact.{STEM}.ia-google-facsimile-pdf-4573991d"
SCAN_SHA = "4573991d962eb6a6391bc2555b8445bdfebd84de1ccffd7828f84e74d308ca77"
FIELDS = ("mass", "form_id", "proper", "cycle", "occurrence", "printed_page", "artifact_page", "english")
STATES = ["cataloged", "acquired", "inspected", "verified"]


def span(pair: list[int]) -> str:
    return str(pair[0]) if pair[0] == pair[1] else f"{pair[0]}-{pair[1]}"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def current_latin() -> dict:
    """The calendar's Latin by ledger slot.  A slot's occurrence counts every appointment
    of that name in the form, with or without a body, as the translation ledger does."""
    document = yaml.load(CALENDAR.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    found = {}
    for section in document["sections"].values():
        for mass in section["masses"]:
            for form in [{"id": "main", "propers": mass.get("propers")}, *(mass.get("forms") or [])]:
                seen: dict[str, int] = {}
                for proper in form.get("propers") or []:
                    name = proper["name"]
                    seen[name] = seen.get(name, 0) + 1
                    if isinstance(proper.get("text"), str):
                        found[mass["key"], form.get("id") or "main", name, seen[name]] = proper["text"]
    return found


def gaps(text: str) -> dict:
    """Each typed gap of the ledger with the place of its block."""
    found = {}
    for block in re.finditer(r"\[\[untranslated\]\]\n(?:(?!\[\[).*\n)*", text):
        row = tomllib.loads(block[0])["untranslated"][0]
        found[row["mass"], row.get("form_id", "main"), row["proper"], row.get("occurrence", 1)] = block
    return found


def main(readings: str, batch: str) -> None:
    rows = json.loads(Path(readings).read_text(encoding="utf-8"))
    ledger = ENGLISH.read_text(encoding="utf-8").rstrip("\n") + "\n"
    latin, blocks, table = current_latin(), gaps(ledger), []
    for row in rows:
        for slot in map(tuple, row["slots"]):
            if latin.get(slot) != row["latin"]:
                raise SystemExit(f"{slot}: the calendar's Latin is not the Latin compared")
            if slot not in blocks:
                raise SystemExit(f"{slot}: no typed English gap")
            if "refused" not in row:
                table.append((slot, row))
    folder = FOLDER / "artifacts" / batch
    if folder.exists():
        raise SystemExit(f"{batch} has landed")

    lines = ["\t".join(FIELDS)] + [
        "\t".join(map(str, (*slot[:3], "all", slot[3], span(row["printed"]), span(row["pdf"]), row["english"])))
        for slot, row in table]
    data = ("\n".join(lines) + "\n").encode("utf-8")
    digest, artifact = sha256(data).hexdigest(), f"artifact.{STEM}.{batch}"
    folder.mkdir(parents=True)
    (folder / "text.tsv").write_bytes(data)
    count = len({row["english"] for _, row in table})
    write(folder / "artifact.toml", ("schema", 2), ("record_type", "artifact"), ("id", artifact), ("edition_id", EDITION),
          ("artifact_type", "normalized-text"), ("media_type", "text/tab-separated-values; charset=utf-8"),
          ("storage", "tracked"), ("rights_status", "public-domain"), ("rights_jurisdiction", "United States"),
          ("rights_basis", "Only ordinary integer-numbered pages of the 1946 printing of the Lasance/Walsh 1945 revised edition, without its lettered inserts, under the registered United States nonrenewal finding for A 110108 and A 192159 in src/sources/inventories/lasance-new-roman-missal-rights-v1.toml. Faithful transcription adds no authorship."),
          ("derived_from", SCAN),
          ("transformation", "Join printed line wraps and line-end hyphenation; set ornamental initials and small capitals as ordinary letters; render the barred versicle sign as V.; omit printed scripture citations. Words, capitals and pointing are as printed. A corrected slip of the printer is named in the ledger entry."),
          ("provenance", f"{count} English texts of sung propers, each read in full on the page images of the identified 1946 facsimile by one Claude agent on {DATE}. The text layer gave the first draft and is not a reading. No second independent reading is recorded here."),
          ("retrieved", DATE), ("sha256", digest), ("byte_size", len(data)),
          ("path", str((folder / "text.tsv").relative_to(ROOT))), ("encoding", "utf-8"), ("indexable", True))

    entries, pages = [], set()
    for number, (slot, row) in enumerate(table, 2):
        mass, form, proper, occurrence = slot
        leaf = [p - 1 for p in row["pdf"]]
        locus = f"Printed p. {span(row['printed'])}; artifact PDF p. {span(row['pdf'])} (IA leaf {span(leaf)})."
        page = f"{batch}-pdf-{span(row['pdf'])}-verify"
        name = f"{batch}-{mass}--{form}--{slug(proper)}--{occurrence}-publish"
        common = (("schema", 2), ("record_type", "passage"))
        if page not in pages:
            pages.add(page)
            write(FOLDER / "passages" / f"{page}.toml", *common, ("id", f"passage.{STEM}.{page}"), ("edition_id", EDITION),
                  ("artifact_id", SCAN), ("artifact_sha256", SCAN_SHA), ("locus", locus),
                  ("artifact_page_ranges", [row["pdf"]]), ("states", STATES), ("verified_on", DATE),
                  ("context", "The sung propers taken from this place were read in full on the page image; the ledger entries that name this passage say which."))
        write(FOLDER / "passages" / f"{name}.toml", *common, ("id", f"passage.{STEM}.{name}"), ("edition_id", EDITION),
              ("artifact_id", artifact), ("artifact_sha256", digest), ("locus", locus),
              ("physical_line_ranges", [[number, number]]), ("states", STATES), ("verified_on", DATE),
              ("context", f"Single TSV body row for {mass} ({form}) {proper}."),
              ("notes", "Historical public-domain English witness, not an approved liturgical translation."))
        many = len(row["slots"])
        note = " ".join(filter(None, (
            "The facing Latin is the chant of the 1962 Missal; accents, spelling, pointing and printed citations are not counted as differences.",
            f"One reading serves the {many} appointments whose 1962 Latin is the same text." if many > 1 else "",
            *row.get("notes", ()), f"Retained Latin UTF-8 SHA-256 {_proper_latin.text_sha256(row['latin'])}.")))
        entries.append("[[entries]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", mass), ("form_id", form), ("proper", proper), ("cycle", "all"), ("occurrence", occurrence),
            ("witness", "lasance-1945-printing-1946"), ("printed_page", span(row["printed"])), ("ia_leaf", leaf[0]),
            ("ia_leaf_range", leaf), ("artifact_id", SCAN), ("passage_id", f"passage.{STEM}.{page}"),
            ("collated", f"English read in full on the page image (printed p. {span(row['printed'])}, PDF p. {span(row['pdf'])}) on {DATE}. The facing Latin was compared with the 1962 Latin by script on the text layer, and on the image wherever the two differed."),
            ("collation_result", "confirmed"), ("publication_artifact_id", artifact), ("publication_artifact_sha256", digest),
            ("publication_passage_id", f"passage.{STEM}.{name}"), ("witness_note", note)))
            + "\n[[entries.translations]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
                ("lang", "en"), ("rights", "public-domain"), ("source_id", EDITION), ("text", row["english"]))) + "\n")

    swap = {blocks[slot].span(): "" for slot, _ in table}
    for row in rows:
        if "refused" in row:
            note = f"{row['refused']} The reader still shows a Bible's English of the cited verses, under that name."
            for slot in map(tuple, row["slots"]):
                old = blocks[slot]
                swap[old.span()] = re.sub(r"(?m)^reason = .*$", lambda _: f'reason = {{ kind = "witness-gap", source_id = {q(EDITION)} }}',
                                          re.sub(r"(?m)^note = .*$", lambda _: f"note = {q(note)}", old[0]))
    first = ledger.index("[[untranslated]]\n")
    parts, at = [ledger[:first], *entries], first
    for (start, end), new in sorted(swap.items()):
        parts += [ledger[at:start], new]
        at = end
    text = "".join([*parts, ledger[at:]]).rstrip("\n") + "\n"
    tomllib.loads(text)
    ENGLISH.write_text(text, encoding="utf-8")
    print(f"{batch}: {len(table)} slots, {count} texts, {len(pages)} places; "
          f"{sum(len(r['slots']) for r in rows if 'refused' in r)} slots refused")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
