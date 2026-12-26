#!/usr/bin/env python3
"""Land the records of Latin that the pre-1955 calendar states itself.

    python3 scripts/latin_backfill/pre1955_rites.py BATCH.json

Write the Latin in `roman-pre-1955/propers.yaml` first, in Bonn's pointing.  BATCH
is one JSON object:

    slug     "pre-1955-..."      names the records
    title    "..."               what the batch holds, for a reader
    texts    [{mass, proper, occurrence, tours, tours_page, bonn_page, corrected, tours_slips}]
    english  [{mass, proper, occurrence, witness, english, pdf, printed, notes, text_structure}]
    gaps     [{mass, proper, occurrence, note, source_id}]
    second_reading  "..."        what a second agent read, or absent when none did
    date     "2026-..."          when the pages were read

`occurrence` counts bodies in `texts`, and every appointment of the name in
`english`, as the two ledgers do.  `tours` is the 1922 wording on one line, without
accents.  A page is [[printed, printed], [PDF, PDF]].  `tours_also` is a second
place in 1922 that completes the text.  `corrected` is null, or the
sentence that says which Bonn misprint yields to 1922.  `tours_slips` maps a word
misprinted in 1922 to the word meant.  `witness` is "lefebvre-1925", or Lasance 1946
when absent.  `antecedent` is "tours", or "lefebvre" when the words stand in
Lefebvre's book of 1925 and the 1922 Missal only names them; `tours` and `tours_page`
then give the wording and the place of that book.  `appointed` marks a text of which
the Missal prints only first words, and says in a sentence where it stands.

The words of the calendar and of 1922 must be the same, apart from the spellings in
`SAME`, the length of the cue that repeats an Introit or antiphon, and how much of the usual ending is
printed.  Any other word stops the run before anything is written.

A place filled here takes the 1962 English of the same place again, unless the batch
gives it an English or a stated gap of its own: then that 1962 English is excluded.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import tomllib
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chant_english import FIELDS, FOLDER, SCAN, SCAN_SHA, STATES, STEM as LASANCE_STEM, slug, span  # noqa: E402
from chant_landing import DATE, ROOT, _proper_latin, q, write  # noqa: E402

CALENDAR = ROOT / "src/sources/calendars/roman-pre-1955/propers.yaml"
LEDGER = ROOT / "src/sources/inventories/roman-pre-1955-proper-latin-provenance-v1.toml"
ENGLISH = ROOT / "src/sources/inventories/roman-pre-1955-proper-translations-v1.toml"
MISSAL = ROOT / "src/sources/works/catholic-church/missale-romanum/editions"
TOURS = "catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam"
TOURS_DIR = MISSAL / "1922-tours-mame-editio-quarta-iuxta-typicam"
TOURS_SHA = "9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005"
BONN = "catholic-church.missale-romanum.2004-bonn-palmarum-reimpressio-editio-28-iuxta-typicam-1920"
BONN_DIR = MISSAL / "2004-bonn-palmarum-reimpressio-editio-28-iuxta-typicam-1920"
BONN_SHA = "b676ce5c9598b434ac6b356dd48a49c7e864deb49a45480db1f2a5068738ca1d"
SAME = (("eumdem", "eundem"), ("eamdem", "eandem"), ("solemn", "sollemn"), ("quatuor", "quattuor"),
        ("foecund", "fecund"), ("genitric", "genetric"), ("genitrix", "genetrix"), ("quotidian", "cotidian"),
        ("praeli", "proeli"), ("inclyt", "inclit"), ("intellig", "intelleg"), ("adstant", "astant"), ("foen", "faen"), ("oboed", "obed"), ("condicion", "condition"), ("poenit", "paenit"))
ENDING = {"dominum", "nostrum", "jesum", "christum", "vivit", "et", "regnat", "cum", "deo", "patre", "in", "unitate", "ejusdem", "etc", "amen"}  # words one book prints of an ending and the other leaves out
RESPONSE = {"ora", "orate", "pro", "nobis", "libera", "nos", "domine", "te", "rogamus", "audi"}
REPEAT = {"domine", "et", "filio", "spiritui", "sancto"}
SAME_WORDS = {"pene": "paene", "alleluja": "alleluia"}
PARENT = ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml"
LASANCE_NAME, LEFEBVRE_NAME = "lasance-1945-printing-1946", "lefebvre-1925"
LEFEBVRE = "gaspar-lefebvre.daily-missal-with-vespers.saint-andre-lohmann-1925"
WITNESSES = {
    LASANCE_NAME: {
        "stem": LASANCE_STEM, "folder": FOLDER, "scan": SCAN, "sha": SCAN_SHA, "free_locus": True,
        "rights": "Only ordinary integer-numbered pages of the 1946 printing of the Lasance/Walsh 1945 revised edition, without its lettered inserts, under the registered United States nonrenewal finding for A 110108 and A 192159 in src/sources/inventories/lasance-new-roman-missal-rights-v1.toml. Faithful transcription adds no authorship."},
    LEFEBVRE_NAME: {
        "stem": LEFEBVRE, "folder": ROOT / "src/sources/works/gaspar-lefebvre/daily-missal-with-vespers/editions/saint-andre-lohmann-1925",
        "scan": f"artifact.{LEFEBVRE}.ccwatershed-scan-pdf", "sha": "28c9046c5acfa19297ab9aeaa14ac4f8d8fcffab1307b51215b94fa4ca6172a2", "free_locus": False,
        "rights": "The separately transcribed English of this early Daily Missal with Vespers is in the United States public domain. Its catalogue-supported 1925 date, approvals in 1924 and 1925, and physical January 1927 library accession bound this original expression before 1931. The texts stand on regular, continuously numbered pages of the registered early printing. The composite scan, modern wrappers and any unrelated inserts are outside this determination."},
}
ANTECEDENTS = {
    "tours": {"stem": TOURS, "folder": TOURS_DIR, "sha": TOURS_SHA, "scan": f"artifact.{TOURS}.ia-scan-pdf-9873693a", "name": "Tours Mame 1922", "short": "Tours",
              "rights": "Faithful transcriptions of complete Latin prayers and chants printed in this 1922 book, which is in the public domain in the United States by its publication before 1931. The basis covers these historical words only.",
              "evidence": "The 1922 Tours missal prints this text in the same rite. That book is in the public domain in the United States, and its transcription is tracked. The Bonn printing supplies pointing and conclusion only."},
    "lefebvre": {"stem": LEFEBVRE, "folder": WITNESSES[LEFEBVRE_NAME]["folder"], "sha": WITNESSES[LEFEBVRE_NAME]["sha"], "scan": WITNESSES[LEFEBVRE_NAME]["scan"],
                 "name": "Lefebvre, Daily Missal with Vespers, 1925", "short": "Lefebvre",
                 "rights": "Faithful transcriptions of Latin texts of the Church printed in the 1925 Daily Missal with Vespers, whose original expression is in the public domain in the United States, as the record of its English states. The basis covers these historical words only.",
                 "evidence": "The 1925 Daily Missal with Vespers prints this text. That printing is in the public domain in the United States, and its transcription is tracked."},
}
READ = "One agent read every text in full on the page images of both printings."
UNREAD = "No second reading is recorded here."


def words(text: str) -> list[str]:
    found = re.findall(r"\w+", text.replace("℣.", " ").replace("℟.", " ").replace("V.", " ").replace("R.", " ").lower())
    for old, new in SAME:
        found = [w.replace(old, new) for w in found]
    return [SAME_WORDS.get(w, w) for w in found]


def same_but_ending(ours: list[str], theirs: list[str]) -> bool:
    """The two agree, or part only in the last words of a conclusion."""
    at = max(len(ours) - 7, 0)
    return all(tag == "equal" or (tag != "replace" and i >= at and set(ours[i:j] + theirs[k:m]) <= ENDING)
               for tag, i, j, k, m in SequenceMatcher(None, ours, theirs, autojunk=False).get_opcodes())


def differences(bonn: str, tours: str, name: str, ours: str = "Bonn") -> list[str]:
    """Each place where spelling, pointing or conclusion differ, with a word of context."""
    a, b = bonn.replace("℣.", "V.").replace("℟.", "R.").split(), tours.split()
    found = []
    for tag, i, j, k, m in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            if i == j or k == m:
                i, k = max(i - 1, 0), max(k - 1, 0)
            found.append(f"{ours} «{' '.join(a[i:j])}», {name} «{' '.join(b[k:m])}»")
    return found


def place(page) -> str:
    many = lambda pair, mark: f"{mark}{'p' if pair[0] != pair[1] else ''}. {span(pair)}"  # noqa: E731
    return f"printed {many(page[0], 'p')}, PDF {many(page[1], 'p')}"


def bodies() -> dict:
    document = yaml.load(CALENDAR.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    found = {}
    for section in document["sections"].values():
        for mass in section["masses"]:
            seen, held = {}, {}
            for proper in mass.get("propers") or []:
                name = proper["name"]
                seen[name] = seen.get(name, 0) + 1
                if isinstance(proper.get("text"), str):
                    held[name] = held.get(name, 0) + 1
                    found[mass["key"], name, held[name]] = (proper["text"], seen[name])
    return found


def ranges(pages: list) -> list:
    out = []
    for first, last in sorted(map(list, pages)):
        if out and first <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], last)
        else:
            out.append([first, last])
    return out


def main(path: str) -> None:
    batch = json.loads(Path(path).read_text(encoding="utf-8"))
    name, title, texts, held = batch["slug"], batch["title"], batch["texts"], bodies()
    second = batch.get("second_reading")
    day = batch.get("date", DATE)
    old = ANTECEDENTS[batch.get("antecedent", "tours")]
    read = f"{READ} {second or UNREAD}"
    ledger, english = LEDGER.read_text(encoding="utf-8"), ENGLISH.read_text(encoding="utf-8")
    known = {(r["mass"], r["proper"], r["occurrence"]) for r in tomllib.loads(ledger)["entries"]}
    for row in texts:
        key = row["mass"], row["proper"], row.get("occurrence", 1)
        if key not in held or key in known:
            raise SystemExit(f"{key}: no such text in the calendar, or already recorded")
        row["latin"], row["appointment"] = held[key]
        ours, theirs = words(row["latin"]), words(row["tours"])
        slips = row.get("tours_slips") or {}
        if missing := set(slips) - set(theirs):
            raise SystemExit(f"{key}: no such slip in the 1922 wording: {missing}")
        theirs = [slips.get(w, w) for w in theirs]
        if ("Antiphon" in row["proper"] or row["proper"] == "Introit") and len(ours) - len(theirs) < 5 and ours[:len(theirs)] == theirs:
            theirs = ours  # the cue that repeats the chant is shorter in 1922
        if row["proper"].startswith("Litany") and [w for w in ours if w not in RESPONSE] == [w for w in theirs if w not in RESPONSE]:
            theirs = ours  # a response stands in full in one printing and as one word in the other
        if row["proper"].startswith("Responsory") and [w for w in ours if w not in REPEAT] == [w for w in theirs if w not in REPEAT]:
            theirs = ours  # one printing gives the repeat and the doxology in full, the other their first words
        if not same_but_ending(ours, theirs):
            raise SystemExit(f"{key}: the words differ: {[(ours[i:j], theirs[k:m]) for t, i, j, k, m in SequenceMatcher(None, ours, theirs, autojunk=False).get_opcodes() if t != 'equal']}")
        row["differences"] = differences(row["latin"], row["tours"], old["short"], "here" if row.get("appointed") else "Bonn")

    # The 1922 wording, a tracked transcription.
    data = ("source_key\ttext\n" + "".join(
        f"{r['mass']}/{slug(r['proper'])}{'-' + str(r['occurrence']) if r.get('occurrence', 1) > 1 else ''}\t{r['tours']}\n" for r in texts)).encode()
    digest = sha256(data).hexdigest()
    latin = f"{name}-latin-{digest[:8]}"
    folder = old["folder"] / "artifacts" / latin
    folder.mkdir(parents=True)
    (folder / "text.tsv").write_bytes(data)
    count = len(texts)
    write(folder / "artifact.toml", ("schema", 2), ("record_type", "artifact"), ("id", f"artifact.{old['stem']}.{latin}"),
          ("edition_id", f"edition.{old['stem']}"), ("artifact_type", "normalized-text"),
          ("media_type", "text/tab-separated-values; charset=utf-8"), ("storage", "tracked"),
          ("rights_status", "public-domain"), ("rights_jurisdiction", "United States"),
          ("rights_basis", old["rights"]),
          ("derived_from", old["scan"]),
          ("transformation", "Join line wraps and division hyphens. Remove stress accents and expand ligatures and short forms of Dominum. Keep the book’s spelling, pointing and conclusions. Leave out headings and the rubrics between texts. V. stands for the versicle sign and R. for the response sign. A misprint is kept."),
          ("retrieved", day), ("notes", read), ("sha256", digest), ("byte_size", len(data)),
          ("path", str((folder / "text.tsv").relative_to(ROOT))), ("encoding", "utf-8"), ("indexable", True))
    passage = (("schema", 2), ("record_type", "passage"))
    locus = f"{title}: {count} prayers and chants"
    write(old["folder"] / "passages" / f"{name}-latin.toml", *passage, ("id", f"passage.{old['stem']}.{name}-latin"),
          ("edition_id", f"edition.{old['stem']}"), ("artifact_id", f"artifact.{old['stem']}.{latin}"), ("artifact_sha256", digest),
          ("locus", f"{locus}, one to a line." if old["stem"] == TOURS else f"{name}-latin"), ("physical_line_ranges", [[2, count + 1]]), ("states", STATES),
          ("verified_on", day), ("context", f"Each line names its Mass and place. {read}"))
    write(old["folder"] / "passages" / f"{name}-page-images.toml", *passage, ("id", f"passage.{old['stem']}.{name}-page-images"),
          ("edition_id", f"edition.{old['stem']}"), ("artifact_id", old["scan"]), ("artifact_sha256", old["sha"]),
          ("locus", f"{locus}." if old["stem"] == TOURS else f"{name}-page-images"), ("artifact_page_ranges", ranges([p[1] for r in texts for p in (r["tours_page"], r.get("tours_also")) if p])), ("states", STATES),
          ("verified_on", day), ("context", f"{read} The reading covers those texts, not the whole pages."))
    write(BONN_DIR / "passages" / f"{name}-page-images.toml", ("schema", 1), ("record_type", "passage"), ("id", f"passage.{BONN}.{name}-page-images"),
          ("edition_id", f"edition.{BONN}"), ("artifact_id", f"artifact.{BONN}.ia-reimpressio-pdf-b676ce5c"), ("artifact_sha256", BONN_SHA),
          ("locus", f"{locus} on PDF pages {', '.join(map(span, ranges([r['bonn_page'][1] for r in texts])))}."), ("states", STATES),
          ("verified_on", day), ("context", f"{read} The reading covers those texts, not the whole pages."))

    # The calendar's wording, a project projection.
    body, at = "", 1
    for row in texts:
        text = row["latin"].rstrip("\n") + "\n"
        row["lines"] = [at, at + text.count("\n") - 1]
        at = row["lines"][1] + 2
        body += ("\n" if body else "") + text
    data = body.encode()
    shown = sha256(data).hexdigest()
    work, date = f"{name}-latin-projection", f"editorial-projection-{day}"
    stem = f"triptych.{work}.{date}"
    top = ROOT / f"src/sources/works/triptych/{work}"
    folder = top / f"editions/{day}-editorial-projection"
    file = folder / f"artifacts/prayers-{shown[:8]}/prayers.txt"
    file.parent.mkdir(parents=True)
    file.write_bytes(data)
    write(top / "work.toml", ("schema", 1), ("record_type", "work"), ("id", f"work.triptych.{work}"),
          ("title", f"Latin of the pre-1955 Roman Missal: {title}"), ("responsible", "Triptych contributors"),
          ("work_type", "editorial-source-projection"), ("languages", ["la"]), ("composed", day),
          ("composed_basis", f"Collation of the Bonn conformed printing with {old['name']}."),
          ("relations", ["work.catholic-church.missale-romanum"]),
          ("description", "Latin that the pre-1955 calendar states itself, because the 1962 rite of the day is another rite and none is inherited."))
    write(folder / "edition.toml", ("schema", 1), ("record_type", "edition"), ("id", f"edition.{stem}"), ("work_id", f"work.triptych.{work}"),
          ("title", f"{title}: {count} Latin prayers and chants"), ("language", "la"), ("publication", "Triptych"),
          ("date", day), ("editors", ["Triptych contributors"]))
    write(file.parent / "artifact.toml", ("schema", 1), ("record_type", "artifact"), ("id", f"artifact.{stem}.prayers-{shown[:8]}"),
          ("edition_id", f"edition.{stem}"), ("artifact_type", "editorial-projection"), ("media_type", "text/plain; charset=utf-8"),
          ("storage", "tracked"), ("rights_status", "project-created"), ("rights_jurisdiction", "United States"),
          ("rights_basis", f"Triptych licenses this editorial transcription and normalization under CC BY 4.0. The words of every text are printed in the public-domain book {old['name']}."),
          ("provenance", f"{read} No text was taken from an uncorrected machine reading."), ("retrieved", day), ("sha256", shown),
          ("byte_size", len(data)), ("path", str(file.relative_to(ROOT))),
          ("projected_from", [f"artifact.{BONN}.ia-reimpressio-pdf-b676ce5c", old["scan"]]),
          ("transformation", f"Join line wraps, remove stress accents, expand ligatures and correct the misprints that the provenance ledger names. Keep the pointing, spelling and printed conclusion of {old['short'] if all(r.get('appointed') for r in texts) else 'Bonn'}. No abbreviated conclusion is expanded."),
          ("indexable", True), ("encoding", "utf-8"))
    write(folder / "passages/all-prayers.toml", ("schema", 1), ("record_type", "passage"), ("id", f"passage.{stem}.all-prayers"),
          ("edition_id", f"edition.{stem}"), ("artifact_id", f"artifact.{stem}.prayers-{shown[:8]}"), ("artifact_sha256", shown),
          ("locus", f"{title}: physical lines 1-{at - 2}, texts divided by a blank line."), ("physical_line_ranges", [[1, at - 2]]),
          ("states", STATES), ("verified_on", day), ("context", f"Each provenance row of the pre-1955 calendar names the lines of its text. {read}"))

    rows = []
    for number, row in enumerate(texts, 2):
        tours, bonn = f"{old['name']}, {place(row['tours_page'])}", place(row["bonn_page"])
        evidence = row["appointed"] if row.get("appointed") else "Read in full on the page image of both printings by one agent. The words agree."
        evidence = evidence + (
            f" Differences of spelling, pointing or conclusion: {'; '.join(row['differences'])}." if row["differences"] else
            " Spelling and pointing agree.") + (f" {row['corrected']}" if row.get("corrected") else "") + "".join(
            f" «{slip}» in {old['short']} is a misprint for «{meant}»." for slip, meant in (row.get("tours_slips") or {}).items())
        rows.append("[[entries]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", row["mass"]), ("form", ""), ("proper", row["proper"]), ("course", ""), ("cycle", ""), ("occurrence", row.get("occurrence", 1)),
            ("text_sha256", _proper_latin.text_sha256(row["latin"])), ("provenance_status", "collated"), ("source_id", f"passage.{stem}.all-prayers"),
            ("source_date", f"{day} project editorial projection; antecedent {old['name']}"),
            ("locator", f"editorial-projection artifact physical lines {span(row['lines'])}; antecedent {tours}"),
            ("relationship", "editorial-projection-exact-to-target"), ("verification_source_id", f"passage.{BONN}.{name}-page-images"),
            ("verification_locator", bonn),
            ("transformations", ["join printed line wraps", "remove stress accents", "expand printed ligatures to ae, or to oe in poena and coetus", "write alleluia with the calendar’s i",
                                 f"keep the other spelling and the pointing of {old['short']}" if row.get("appointed") else "keep Bonn’s other spelling, pointing and conclusion"]),
            ("provenance_evidence", evidence), ("provenance_authority", f"Triptych editorial projection verified on the page images of {old['name']}" if row.get("appointed")
             else f"Triptych editorial projection verified by page-image collation of the Bonn and {old['short']} printings"),
            ("provenance_confidence", "high"), ("publication_status", "permitted"), ("publication_basis", "public-domain"),
            ("surfaces", ["web", "download", "print", "cli", "corpus-data", "public-git"]),
            ("publication_source_ids", [f"artifact.{old['stem']}.{latin}", f"artifact.{stem}.prayers-{shown[:8]}"]),
            ("publication_locator", f"{tours}; tracked transcription line {number}; artifact rights_status public-domain"),
            ("publication_evidence", old["evidence"]))))
    ledger = ledger.rstrip("\n") + "\n\n" + "\n".join(rows)
    tomllib.loads(ledger)

    filled = {(r["mass"], r["proper"], r["appointment"]) for r in texts}
    at = {(m, p, n): seen for (m, p, n), (_, seen) in held.items() if (m, p, n) in known}
    standing = filled | {(m, p, seen) for (m, p, _), seen in at.items()}
    own = {(r["mass"], r["proper"], r.get("occurrence", 1)) for r in [*(batch.get("english") or []), *(batch.get("gaps") or [])]}
    if own - standing:
        raise SystemExit(f"English or a gap for a place without Latin: {sorted(own - standing)}")
    freed = []

    def keep(block: re.Match) -> str:
        row = tomllib.loads(block[0])["inherited_inapplicable"][0]
        key = row["mass"], row["proper"], row["occurrence"]
        if key not in filled or key in own:
            return block[0]
        freed.append(key)
        return ""

    english = re.sub(r"\[\[inherited_inapplicable\]\]\n(?:(?!\[\[|#).*\n)*", keep, english)
    listed = {(r["mass"], r["proper"], r["occurrence"]) for r in tomllib.loads(english)["inherited_inapplicable"]}
    parent = tomllib.loads(PARENT.read_text(encoding="utf-8"))
    shut = [f"[[inherited_inapplicable]]\nrecord = {q(kind)}\nmass = {q(r['mass'])}\nform_id = \"main\"\nproper = {q(r['proper'])}\n"
            f"cycle = \"all\"\noccurrence = {r['occurrence']}\nreason = \"recension-replaced\"\nbasis = \"calendar-departure\"\n\n"
            for table, kind in (("entries", "entry"), ("untranslated", "untranslated")) for r in parent.get(table, [])
            if (key := (r["mass"], r["proper"], r.get("occurrence", 1))) in own - listed and r.get("form_id", "main") == "main"]
    first = english.index("[[inherited_inapplicable]]\n")
    english = english[:first] + "".join(shut) + english[first:]
    added = []
    for witness in WITNESSES:
        rows_ = [r for r in batch.get("english") or [] if r.get("witness", LASANCE_NAME) == witness]
        added += land_english(name, title, witness, rows_, second or UNREAD, date=day) if rows_ else []
    english = english.rstrip("\n") + "\n\n" + "".join(
        "[[untranslated]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", r["mass"]), ("form_id", "main"), ("proper", r["proper"]), ("cycle", "all"), ("occurrence", r.get("occurrence", 1)),
            ("lang", "en"), ("extent", "body"), ("availability", "unavailable"), ("note", r["note"])))
        + f"reason = {{kind = \"witness-gap\", source_id = {q(r['source_id'])}}}\n\n" for r in batch.get("gaps") or [])
    english = english.rstrip("\n") + "\n"
    if added:
        first = english.index("[[untranslated]]\n") if "[[untranslated]]\n" in english else len(english)
        english = english[:first] + "".join(added) + english[first:]
    tomllib.loads(english)
    LEDGER.write_text(ledger, encoding="utf-8")
    ENGLISH.write_text(english, encoding="utf-8")
    receipt = ROOT / f"workflows/reviews/{name}-{day}/admission.json"
    receipt.parent.mkdir(parents=True)
    receipt.write_text(json.dumps({
        "schema": "triptych-latin-admission-receipt/v1", "recorded_on": day, "calendar": "roman-pre-1955",
        "provenance_ledger": str(LEDGER.relative_to(ROOT)), "latin_reading": {"collating_agent": READ, "independent_agent": second},
        "suppression_of_1962_english_removed": [list(k) for k in sorted(freed)],
        "suppression_of_1962_english_added": len(shut),
        "texts": [{"mass": r["mass"], "proper": r["proper"], "bonn": place(r["bonn_page"]), "tours": place(r["tours_page"]),
                   "text_sha256": _proper_latin.text_sha256(r["latin"]), "corrected_misprint": r.get("corrected"),
                   "differences": r["differences"]} for r in texts]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{name}: {count} Latin texts, {len(added)} English texts, {len(freed)} suppressions of 1962 English removed")


def transcript(rows: list[list]) -> str:
    """One text to a line; a text of several verses makes the whole table hold its texts as JSON."""
    header, several = list(FIELDS), any("\n" in row[-1] for row in rows)
    if several:
        header[-1] = "english_json"
        rows = [[*row[:-1], json.dumps(row[-1], ensure_ascii=False)] for row in rows]
    table = io.StringIO()
    csv.writer(table, delimiter="\t", lineterminator="\n").writerows([header, *rows])
    return table.getvalue()


def land_english(name: str, title: str, witness: str, rows: list, second: str, *, date: str = DATE,
                 rite: str = "the rites before 1955", cut: str = "", default_note: str = "The facing Latin has the words of the 1922 Tours missal.") -> list[str]:
    """One transcription of a witness, its passages, and the ledger entries that quote it.

    `cut` says which printed words the transcription leaves out, where it leaves any out.
    """
    w = WITNESSES[witness]
    stem, edition, top, scan = w["stem"], f"edition.{w['stem']}", w["folder"], w["scan"]
    label = f"{name}-en"
    data = transcript([[r["mass"], "main", r["proper"], "all", r.get("occurrence", 1), span(r["printed"]), span(r["pdf"]), r["english"]]
                       for r in rows]).encode()
    digest, artifact, folder = sha256(data).hexdigest(), f"artifact.{stem}.{label}", top / "artifacts" / label
    folder.mkdir(parents=True)
    (folder / "text.tsv").write_bytes(data)
    write(folder / "artifact.toml", ("schema", 2), ("record_type", "artifact"), ("id", artifact), ("edition_id", edition),
          ("artifact_type", "normalized-text"), ("media_type", "text/tab-separated-values; charset=utf-8"), ("storage", "tracked"),
          ("rights_status", "public-domain"), ("rights_jurisdiction", "United States"), ("rights_basis", w["rights"]),
          ("derived_from", scan),
          ("transformation", "Join printed line wraps and line-end hyphenation; set ornamental initials, small capitals and italic words as ordinary letters; write the versicle sign as V. and the response sign as R.; close up spaces before punctuation; omit printed scripture citations and page references. Words, capitals and pointing are as printed. \\n marks the end of a verse line or, doubled, of a paragraph." + (f" {cut}" if cut else "")),
          ("provenance", f"{len(rows)} English texts of {rite} ({title}), each read in full on the page images of the identified facsimile by one agent on {date}. {second}"),
          ("retrieved", date), ("sha256", digest), ("byte_size", len(data)),
          ("path", str((folder / "text.tsv").relative_to(ROOT))), ("encoding", "utf-8"), ("indexable", True))
    entries, pages = [], set()
    for number, row in enumerate(rows, 2):
        occurrence = row.get("occurrence", 1)
        leaf = [p - 1 for p in row["pdf"]]
        printed = f"Printed p. {span(row['printed'])}; artifact PDF p. {span(row['pdf'])} (IA leaf {span(leaf)})."
        page = f"{label}-pdf-{span(row['pdf'])}-verify"
        one = f"{label}-{row['mass']}--main--{slug(row['proper'])}--{occurrence}-publish"
        locus = printed if w["free_locus"] else f"{row['mass']}-pdf-{span(row['pdf'])}"  # the two passages of a text name one place
        common = (("schema", 2), ("record_type", "passage"))
        if page not in pages:
            pages.add(page)
            write(top / "passages" / f"{page}.toml", *common, ("id", f"passage.{stem}.{page}"), ("edition_id", edition),
                  ("artifact_id", scan), ("artifact_sha256", w["sha"]), ("locus", locus), ("artifact_page_ranges", [row["pdf"]]),
                  ("states", STATES), ("verified_on", date),
                  ("context", f"{printed} The texts taken from this place were read in full on the page image; the ledger entries that name this passage say which."))
        write(top / "passages" / f"{one}.toml", *common, ("id", f"passage.{stem}.{one}"), ("edition_id", edition),
              ("artifact_id", artifact), ("artifact_sha256", digest), ("locus", locus), ("physical_line_ranges", [[number, number]]),
              ("states", STATES), ("verified_on", date), ("context", f"{printed} Single TSV body row for {row['mass']} {row['proper']}."),
              ("notes", "Historical public-domain English witness, not an approved liturgical translation."))
        note = " ".join([*row.get("notes", ())] or [default_note])
        structure = row.get("text_structure")
        entries.append("[[entries]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
            ("mass", row["mass"]), ("form_id", "main"), ("proper", row["proper"]), ("cycle", "all"), ("occurrence", occurrence),
            ("witness", witness), ("printed_page", span(row["printed"])), ("ia_leaf", leaf[0]), ("ia_leaf_range", leaf),
            ("artifact_id", scan), ("passage_id", f"passage.{stem}.{page}"),
            ("collated", f"English and facing Latin read in full on the page image (printed p. {span(row['printed'])}, PDF p. {span(row['pdf'])}) on {date}."),
            ("collation_result", "confirmed"), ("publication_artifact_id", artifact), ("publication_artifact_sha256", digest),
            ("publication_passage_id", f"passage.{stem}.{one}"), ("witness_note", note)))
            + "\n[[entries.translations]]\n" + "".join(f"{k} = {q(v)}\n" for k, v in (
                ("lang", "en"), ("rights", "public-domain"), ("source_id", edition), ("text", row["english"])))
            + (f"text_structure = {inline(structure)}\n" if structure else "") + "\n")
    return entries


def inline(value) -> str:
    if isinstance(value, dict):
        return "{" + ", ".join(f"{k} = {inline(v)}" for k, v in value.items()) + "}"
    return "[" + ", ".join(map(inline, value)) + "]" if isinstance(value, list) else q(value)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
