#!/usr/bin/env python3
"""Land the records of rites that the 1962 Missal prints before a Mass.

    python3 scripts/latin_backfill/roman1962_rites.py BATCH.json

Write the Latin in `roman-1962/propers.yaml` first, as the 1962 page prints it.  The
1922 wording and the English come from the tracked transcriptions that
`pre1955_rites.py` made for the older form of the same rite.  BATCH is one object:

    slug     "1962-..."     names the records
    title    "..."          what the batch holds, for a reader
    mass     "..."          the 1962 Mass or rite that holds the texts
    older    "..."          the pre-1955 rite, and the start of the transcriptions' names
    texts    [{proper, page, number, tours_page, changes, note}]
    english  [{proper, cuts, note}]
    date     "2026-..."     when the 1962 pages were read
    second_reading  "..."   what a second agent read, or absent when none did

`changes` lists [1922 words, 1962 words, reason]: every place where the 1962 book
changes the words.  It counts at the last place of those words.  Any other difference stops the run
before anything is written.
`cuts` lists words of the printed English that answer Latin which the 1962 book left
out.  They are taken away, and nothing is put in their place.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import tomllib
from hashlib import sha256
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pre1955_rites as rites  # noqa: E402
from chant_english import STATES, slug, span  # noqa: E402
from chant_landing import CALENDAR, ENGLISH, LEDGER, ROOT, TARGET, TARGET_SHA, TARGET_STEM, WORK, _proper_latin, q, write  # noqa: E402

RIGHTS = "src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml"
PREEXISTING = (
    "The wording is preexisting material of the 1962 typical edition under 17 U.S.C. 103(b), which gives a revised edition no exclusive "
    "right in material it did not contribute. The independent public-domain witness is Mame Tours 1922. The position is settled for the "
    f"repository at {RIGHTS}, which requires exactly this pairing of 103(b) with a public-domain witness.")
STEPS = ["join printed line wraps", "remove stress accents", "expand printed ae/oe ligatures to ae/oe",
         "normalise consonantal i to the calendar's j orthography", "apply the target printing's punctuation",
         "omit marginal numbers and printed scripture citations"]


def held(mass: str) -> dict:
    """Each part of the Mass that has words: the words without its marked rubrics, and the words themselves."""
    document = yaml.load(CALENDAR.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    row = next(m for s in document["sections"].values() for m in s["masses"] if m["key"] == mass)
    found = {}
    for proper in row["propers"]:
        text = proper.get("text")
        if isinstance(text, str):
            spoken = text
            for action in reversed((proper.get("text_structure") or {}).get("actions") or []):
                at = action["offset"]
                if spoken[at:at + len(action["text"])] != action["text"]:
                    raise SystemExit(f"{proper['name']}: a marked rubric is not at its place")
                spoken = spoken[:at] + spoken[at + len(action["text"]):]
            if proper["name"] in found:
                raise SystemExit(f"{proper['name']}: two parts have this name")
            found[proper["name"]] = spoken, text
    return found


def transcription(folder: Path, start: str) -> tuple[str, list[dict]]:
    """The one tracked transcription whose name starts so: its artifact id and its rows."""
    paths = sorted(folder.glob(f"artifacts/{start}*/text.tsv"))
    if len(paths) != 1:
        raise SystemExit(f"{start}: {len(paths)} transcriptions")
    record = tomllib.loads((paths[0].parent / "artifact.toml").read_text(encoding="utf-8"))
    with paths[0].open(encoding="utf-8", newline="") as file:
        quoting = csv.QUOTE_NONE if "source_key" in paths[0].open(encoding="utf-8").readline() else csv.QUOTE_MINIMAL
        return record["id"], list(csv.DictReader(file, delimiter="\t", quoting=quoting))


def replaced(found: list[str], changes: list, where: str) -> list[str]:
    for old, new, _ in changes:
        old, new = rites.words(old), rites.words(new)
        places = [i for i in range(len(found) - len(old) + 1) if found[i:i + len(old)] == old]
        if not old or not places:
            raise SystemExit(f"{where}: 1922 has no «{' '.join(old)}»")
        found = found[:places[-1]] + new + found[places[-1] + len(old):]
    return found


def main(path: str) -> None:
    batch = json.loads(Path(path).read_text(encoding="utf-8"))
    name, title, mass, texts, date = (batch[k] for k in ("slug", "title", "mass", "texts", "date"))
    second = batch.get("second_reading") or rites.UNREAD
    read = f"Each text was read in full by one Claude agent on the page image of the 1962 facsimile, and before that on the page image of the 1922 printing. {second}"
    ledger, english, bodies = LEDGER.read_text(encoding="utf-8"), ENGLISH.read_text(encoding="utf-8"), held(mass)
    known = {(r["mass"], r["proper"]) for r in tomllib.loads(ledger)["entries"]}
    tours_id, rows = transcription(rites.TOURS_DIR, f"{batch['older']}-latin-")
    tours = {r["source_key"].split("/", 1)[1]: (number, r["text"]) for number, r in enumerate(rows, 2)}
    for row in texts:
        part = row["proper"]
        if part not in bodies or (mass, part) in known:
            raise SystemExit(f"{part}: no such text in the calendar, or already recorded")
        spoken, row["latin"] = bodies[part]
        row["line"], old = tours[slug(part)]
        ours, theirs = rites.words(spoken), replaced(rites.words(old), row.get("changes") or [], part)
        if ours != theirs:
            at = next((i for i, (a, b) in enumerate(zip(ours, theirs)) if a != b), min(len(ours), len(theirs)))
            raise SystemExit(f"{part}: the words differ: 1962 {ours[at - 2:at + 8]}, 1922 {theirs[at - 2:at + 8]}")

    edition = f"editorial-projection-{date}-{name}"
    stem, folder = f"triptych.{WORK}.{edition}", ROOT / f"src/sources/works/triptych/{WORK}/editions/{date}-{name}"
    at, body = 1, ""
    for row in texts:
        text = row["latin"].rstrip("\n") + "\n"
        row["lines"] = [at, at + text.count("\n") - 1]
        at = row["lines"][1] + 2
        body += ("\n" if body else "") + text
    data = body.encode()
    digest = sha256(data).hexdigest()
    artifact, file = f"artifact.{stem}.latin-{digest[:8]}", folder / f"artifacts/latin-{digest[:8]}/latin.txt"
    file.parent.mkdir(parents=True)
    file.write_bytes(data)
    write(folder / "edition.toml", ("schema", 1), ("record_type", "edition"), ("id", f"edition.{stem}"), ("work_id", f"work.triptych.{WORK}"),
          ("title", title), ("language", "la"), ("date", date), ("editors", ["Triptych contributors"]),
          ("publication", "Editorial transcription of historical texts in a public-domain printing, collated to the 1962 printed appointments."),
          ("authority", "Triptych editorial transcription"), ("jurisdiction", "United States"))
    write(file.parent / "artifact.toml", ("schema", 1), ("record_type", "artifact"), ("id", artifact), ("edition_id", f"edition.{stem}"),
          ("artifact_type", "editorial-projection"), ("media_type", "text/plain; charset=utf-8"), ("storage", "tracked"),
          ("rights_status", "project-created"), ("rights_jurisdiction", "United States"),
          ("rights_basis", "The words of every body stand in the public-domain Mame Tours 1922 printing, apart from the conclusions, repeats and directions that its ledger row states; the 1962 edition gains no right in the older words (17 U.S.C. 103(b)). Triptych releases its editorial transcription under CC BY 4.0."),
          ("retrieved", date), ("sha256", digest), ("byte_size", len(data)), ("path", str(file.relative_to(ROOT))),
          ("encoding", "utf-8"), ("indexable", True),
          ("projected_from", [f"artifact.{rites.TOURS}.ia-scan-pdf-9873693a", f"artifact.{TARGET_STEM}.cmaa-facsimile-pdf"]),
          ("provenance", read), ("transformation", "; ".join(STEPS) + ". Bodies are divided by one empty line."))
    write(folder / "passages/latin.toml", ("schema", 1), ("record_type", "passage"), ("id", f"passage.{stem}.latin"), ("edition_id", f"edition.{stem}"),
          ("artifact_id", artifact), ("artifact_sha256", digest), ("locus", f"{len(texts)} bodies in printed order."), ("states", STATES),
          ("verified_on", date), ("context", f"The printed wording of each prayer or chant. Each ledger row names its own physical lines. {read}"),
          ("physical_line_ranges", [[1, at - 2]]))
    pages = rites.ranges([r["page"][1] for r in texts])
    write(TARGET / f"passages/{name}.toml", ("schema", 1), ("record_type", "passage"), ("id", f"passage.{TARGET_STEM}.{name}"),
          ("edition_id", f"edition.{TARGET_STEM}"), ("artifact_id", f"artifact.{TARGET_STEM}.cmaa-facsimile-pdf"), ("artifact_sha256", TARGET_SHA),
          ("locus", f"{title}: artifact PDF pp. {', '.join(map(span, pages))}"), ("states", STATES),
          ("context", "The target transcription witness for wording and pointing; it is not the rights authority for publishing them."), ("verified_on", date),
          ("notes", f"{read} Publication rights come from the 1922 printing and from 17 U.S.C. 103(b); see {RIGHTS}."))

    out = []
    for row in texts:
        page, older = (f"printed p. {span(p[0])}, artifact PDF p. {span(p[1])}" for p in (row["page"], row["tours_page"]))
        changes = [f"{why}: 1922 «{old}», 1962 «{new}»" for old, new, why in row.get("changes") or []]
        out.append("[[entries]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", mass), ("form", ""), ("proper", row["proper"]), ("course", ""), ("cycle", ""), ("occurrence", 1),
            ("text_sha256", _proper_latin.text_sha256(row["latin"])), ("provenance_status", "collated"), ("source_id", f"passage.{stem}.latin"),
            ("source_date", f"{date} project editorial projection; antecedent Mame Tours 1922"),
            ("locator", f"editorial-projection artifact physical lines {span(row['lines'])}; antecedent Mame Tours 1922, {older}"),
            ("relationship", "editorial-projection-exact-to-target"), ("verification_source_id", f"passage.{TARGET_STEM}.{name}"),
            ("verification_locator", f"printed p. {span(row['page'][0])}, no{'s' if '-' in row['number'] else ''}. {row['number']}; artifact PDF p. {span(row['page'][1])}"),
            ("transformations", STEPS + changes),
            ("provenance_evidence", f"The projection lines reproduce the calendar body exactly. The 1962 reading was established on that edition's page image ({page}) and compared word by word with the tracked transcription of the 1922 printing ({older}). "
             + (f"The words are the same, apart from what the 1962 book changes: {'; '.join(changes)}." if changes else "None is added, dropped or replaced.")
             + f" Accents, ligatures, i/j, capitals and pointing are not counted as differences. {read}"),
            ("provenance_authority", "Triptych editorial projection verified by page-image collation against the 1962 target edition"),
            ("provenance_confidence", "high"), ("publication_status", "permitted"), ("publication_basis", "public-domain"),
            ("surfaces", ["web", "download", "print", "cli", "corpus-data", "public-git"]),
            ("publication_source_ids", [artifact, tours_id]),
            ("publication_locator", f"Mame Tours 1922, {older}; tracked transcription line {row['line']}; artifact rights_status public-domain"),
            ("publication_evidence", PREEXISTING))))
    ledger = ledger.rstrip("\n") + "\n\n" + "\n".join(out)
    tomllib.loads(ledger)

    # The English of the older rite, less the words that answer dropped Latin.
    english_id, rows = transcription(rites.WITNESSES[rites.LEFEBVRE_NAME]["folder"], f"{batch['older']}-en")
    printed, quoted = {r["proper"]: r for r in rows}, []
    many = lambda s: [int(n) for n in (s.split("-") * 2)[:2]]  # noqa: E731
    for row in batch["english"]:
        old = printed[row["proper"]]
        text = json.loads(old["english_json"]) if "english_json" in old else old["english"]
        for cut in row.get("cuts") or []:
            if text.count(cut) != 1:
                raise SystemExit(f"{row['proper']}: the English has «{cut}» {text.count(cut)} times")
            text = text.replace(cut, "")
        notes = [f"Lefebvre prints here «{c.strip()}», for Latin that the 1962 Missal does not have; these words are left out." for c in row.get("cuts") or []]
        structure = row.get("text_structure")
        if structure:
            structure = {"text_sha256": sha256(text.encode()).hexdigest(), **structure}
        elif "\n\n" in text:
            starts = [0, *(m.end() for m in re.finditer(r"\n\n", text))]
            structure = {"text_sha256": sha256(text.encode()).hexdigest(),
                         "checked": f"Lefebvre 1925, printed p. {old['printed_page']}, PDF p. {old['artifact_page']}, read on the page image; paragraphs as printed.",
                         "stanzas": [{"offset": o, "opens": " ".join(text[o:].split()[:3])} for o in starts]}
        quoted.append({"mass": mass, "proper": row["proper"], "witness": rites.LEFEBVRE_NAME, "english": text, "pdf": many(old["artifact_page"]),
                       "printed": many(old["printed_page"]), "notes": [*notes, *([row["note"]] if row.get("note") else [])], "text_structure": structure})
    cut = "Words of a prayer that answer Latin which the 1962 Missal does not have are left out, and none is put in their place; the translation ledger names them at each text." if any(r.get("cuts") for r in batch["english"]) else ""
    added = rites.land_english(name, title, rites.LEFEBVRE_NAME, quoted, f"The wording is that of the tracked transcription {english_id}.", rite="rites before a Mass in the 1962 Missal", cut=cut,
                               default_note="The facing Latin has the words of the 1962 Missal.")
    first = english.index("[[untranslated]]\n")
    english = english[:first] + "".join(added) + english[first:]
    tomllib.loads(english)
    LEDGER.write_text(ledger, encoding="utf-8")
    ENGLISH.write_text(english, encoding="utf-8")
    print(f"{name}: {len(texts)} Latin texts, {len(added)} English texts")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
