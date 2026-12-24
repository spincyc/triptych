"""Per-body target attestations in any number, each naming how it was checked.

This is the successor that guidance/recensions.md section 10.4 asks for. The
three frozen Bonn cohorts keep their own validator in
`_proper_target_overrides`; this module owns every later batch.

One inventory holds one batch. It accounts for every direct Latin body of the
Masses it names: a body is attested, or it is listed unresolved with a reason.
An attested row binds the inherited body it answers, the attested body (one line
of a tracked text artifact), the printed place in the witness and in the
public-domain control, and one evidence class. The class is a claim about
method, and each class may cite only source passages whose recorded states
support it, so a machine collation cannot be written down as a page reading.

Agreement of words is recomputed here on every load; it is not taken from the
inventory. A stale body, an unknown or repeated owner, a missing review, or a
class without its evidence refuses the whole batch.

The 1922 printing cannot answer for a Mass that is later than it, nor settle a
place where it and the witness disagree. A batch may therefore name a second
control, a later public-domain printing. Two classes of their own rest on it, a
row that uses it states its place there apart from any 1922 place, and its
words must stand in the tracked Latin extract that the rights finding covers.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass
import functools
import hashlib
import json
from pathlib import Path
import re
import tomllib
import unicodedata

import _calendars
import _proper_target_overrides as frozen

SCHEMA = "triptych-proper-target-attestations/v1"
REVIEW_SCHEMA = "triptych-proper-target-attestation-review/v1"
INFIX = "-proper-target-attestations-"
SUFFIX = "-v1.toml"
CALENDAR, BASE = frozen.CALENDAR, frozen.BASE

TOP_FIELDS = {"schema", "calendar", "base_calendar", "batch", "collated_on", "masses",
              "evidence_sha256", "transformations", "body", "witness", "control",
              "review", "entries", "unresolved"}
WITNESS_FIELDS = {"edition_id", "artifact_id", "artifact_sha256", "label", "passages"}
COORDINATE = ("mass", "form_id", "proper", "course", "cycle", "occurrence")
ENTRY_FIELDS = {*COORDINATE, "base_text_sha256", "text_sha256", "line", "evidence",
                "witness_place", "control_place", "conclusion", "inherited_conclusion"}
OPTIONAL_ENTRY_FIELDS = {"spots_read", "corrections", "variants", "printed_under", "note"}
SECOND_CONTROL = "second_control"
SECOND_CONTROL_FIELDS = {"second_control_place", "second_control_line"}
PRINTINGS = ("witness", "control", SECOND_CONTROL)
PLACE = re.compile(r"printed p\. \[?[0-9]+\]?, PDF p\. [0-9]+, (?:left|right) column"
                   r"(?:, continuing on PDF p\. [0-9]+|, continuing in the right column)?")
UNRESOLVED_FIELDS = {*COORDINATE, "base_text_sha256", "reason", "detail"}
UNRESOLVED_REASONS = frozenset({
    "not-found-in-witness",          # the witness prints no such words where they were sought
    "not-in-public-domain-control",  # in the witness only, so no publication basis is shown
    "different-words",               # a real variant, not yet read on both page images
    "appointment-not-established",   # the words stand elsewhere; this Mass's use is not shown
    "machine-reading-inconclusive",  # the scan's text is too damaged and no page was read
    "awaiting-independent-reading",  # collated, and read by the collator only
    "not-collated",                  # a chant or composite body this batch did not compare
})


@dataclass(frozen=True)
class Evidence:
    """One method: the passages it may cite, and what a reader is told."""

    passage: str        # which `passages` key both witness tables must supply
    verified: bool      # whether those passages must record a page-image reading
    receipt: str        # the review-receipt list that must name the row, if any
    confidence: str
    public: str
    controls: tuple[str, ...] = ("control",)  # the printings that show the publication basis

    @property
    def three_printings(self) -> bool:
        return len(self.controls) > 1


EVIDENCE = {
    "page-images-read": Evidence(
        "page_images", True, "page_reads", "high",
        "read on the page images of this printing and of the 1922 Tours missal"),
    "typeset-and-scan-text": Evidence(
        "text_layers", False, "", "medium",
        "the typeset text of this printing agrees word for word with machine readings of "
        "the 1922 Tours missal; the page images were not read for this prayer"),
    "typeset-and-scan-text-spots-read": Evidence(
        "text_layers", False, "spot_reads", "medium",
        "the typeset text of this printing agrees word for word with machine readings of "
        "the 1922 Tours missal; only the words the machine missed were read on the page image"),
    "page-images-read-schott-1929": Evidence(
        "page_images", True, "page_reads", "high",
        "read on the page images of this printing and of the 1929 Schott missal; "
        "the 1922 Tours missal does not print this text", (SECOND_CONTROL,)),
    "page-images-read-three-printings": Evidence(
        "page_images", True, "page_reads", "high",
        "read on the page images of this printing, of the 1922 Tours missal and of the 1929 "
        "Schott missal; where they differ, the text follows the two that agree",
        ("control", SECOND_CONTROL)),
}
READ_IN_FULL = frozenset(name for name, one in EVIDENCE.items() if one.verified)

# Spelling is not wording (guidance/propers-for-agents.md, ruling of 2026-09-03).
# Letters are folded first (case, accents, ligatures, i/j, u/v, oe/ae); this closed
# table then joins received spellings of one word. Extend it only with a pair a
# witness prints, never with two different words.
SPELLINGS = tuple((re.compile(pattern), to) for pattern, to in (
    (r"sollemn", "solemn"), (r"genetri", "genitri"), (r"natalici", "nataliti"),
    (r"condicion", "condition"), (r"^repul", "reppul"), (r"^faecund", "fecund"),
    (r"^faet", "fet"), (r"adulesc", "adolesc"), (r"solaci", "solati"),
    (r"^commess", "comess"), (r"^adst", "ast"), (r"^millia$", "milia"),
    (r"^eumdem$", "eundem"), (r"^eamdem$", "eandem"), (r"^obaed", "obed"),
    (r"^iustici", "iustiti"), (r"negoci", "negoti"), (r"^exsul", "exul"),
    (r"^exsp", "exp"), (r"^exst", "ext"), (r"^exsec", "exec"), (r"^exseq", "exeq"),
    (r"intelleg", "intellig"), (r"^bracch", "brach"), (r"umquam$", "unquam"),
    (r"^caen(a|ae|am|is|as)$", r"cen\1"),
))
# The words of the concluding formulas; "r" is the printed response sign before Amen.
FORMULA_WORDS = frozenset(
    "per dominum nostrum iesum christum filium tuum qui tecum uiuit uiuis et regnat regnas "
    "r in unitate eiusdem spiritus sancti deus omnia saecula saeculorum amen eundem cum deo "
    "patre eodem spiritu sancto".split())


def words(text: str) -> list[str]:
    """The words of a text, folded only by the declared transformations."""
    return list(_words(text))


@functools.lru_cache(maxsize=1 << 15)
def _words(text: str) -> tuple[str, ...]:
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    for old, new in (("æ", "ae"), ("œ", "ae"), ("oe", "ae"), ("j", "i"), ("v", "u")):
        text = text.replace(old, new)
    return tuple(_spelled(word) for word in re.findall(r"[a-z]+", text))


@functools.lru_cache(maxsize=None)
def _spelled(word: str) -> str:
    for pattern, to in SPELLINGS:
        word = pattern.sub(to, word)
    return word


def split(text: str, conclusion: str) -> str:
    """The petition: the body without its stated literal conclusion."""
    if not isinstance(conclusion, str) or (conclusion and not text.rstrip().endswith(conclusion)):
        raise ValueError("body does not end with its stated conclusion")
    if any(word not in FORMULA_WORDS for word in words(conclusion)):
        raise ValueError("a conclusion may hold only the words of a concluding formula")
    return text.rstrip()[:len(text.rstrip()) - len(conclusion)]


def conclusion_kind(conclusion: str) -> tuple[str, ...]:
    return tuple(words(conclusion)[:2])


def passages_for(table: dict, evidence: Evidence) -> str:
    return (table.get("passages") or {}).get(evidence.passage) or ""


def digest_rows(rows: list[dict]) -> str:
    """The review pins every accepted row by one digest of its canonical form."""
    return frozen.digest(json.dumps(rows, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode())


def row_name(row: dict) -> str:
    return "|".join(str(row[field]) for field in COORDINATE)


def context_for(table: dict, evidence: str) -> dict:
    return {"scope": "witness-state-only", "edition_id": table["edition_id"],
            "artifact_id": table["artifact_id"], "artifact_sha256": table["artifact_sha256"],
            "label": table["label"], "civil_date_authority": False,
            "evidence": EVIDENCE[evidence].public}


def public_context(context: object) -> dict | None:
    """The witness and the method, in words a reader can use; never the proof."""
    if (not isinstance(context, dict) or context.get("civil_date_authority") is not False
            or {**context, "evidence": None} != {**frozen.CONTEXT, "evidence": None}):
        return None
    projected = {**frozen.PUBLIC_CONTEXT, "evidence": context.get("evidence")}
    return projected if is_public_context(projected) else None


def is_public_context(context: object) -> bool:
    return (isinstance(context, dict)
            and {key: value for key, value in context.items() if key != "evidence"}
            == frozen.PUBLIC_CONTEXT
            and context.get("civil_date_authority") is False
            and context.get("evidence") in {one.public for one in EVIDENCE.values()})


def owners(document: dict, masses: set[str]) -> dict[tuple, tuple[dict, str]]:
    """Every direct body of the named inherited Masses: coordinate -> (node, form name)."""
    found: dict[tuple, tuple[dict, str]] = {}
    index = _calendars.mass_index(document)
    for key in masses:
        mass = index.get(key)
        if not isinstance(mass, dict):
            raise ValueError(f"target owner Mass {key!r} is missing")
        stamp = mass.get(_calendars.RECENSION) or {}
        if stamp.get("text_from") != BASE or stamp.get("stated"):
            raise ValueError(f"target owner Mass {key!r} is not inherited from the pinned base")
        groups = [("main", "", mass.get("propers"))]
        groups += [(str(form.get("id") or ""), str(form.get("name") or ""), form.get("propers"))
                   for form in mass.get("forms") or []]
        for form_id, form_name, propers in groups:
            counts: dict[str, int] = {}
            for proper in propers or []:
                if not isinstance(proper, dict):
                    continue
                if any(isinstance(proper.get(course), dict) for course in ("cycles", "weekday_cycles")):
                    raise ValueError("this schema does not carry cycle-owned bodies")
                if isinstance(proper.get("text"), str) and not proper.get("takes_from"):
                    name = str(proper.get("name") or "")
                    counts[name] = counts.get(name, 0) + 1
                    found[(key, form_id, name, "", "", counts[name])] = (proper, form_name)
    return found


def evidence_fingerprint(identifiers: list[str], sources: dict) -> str:
    return frozen.evidence_fingerprint(
        {"source_id": identifiers[0], "target_passage_id": identifiers[1],
         "provenance": {"publication_source_ids": identifiers[2:]}}, sources)


def body_lines(root: Path, body: dict, sources: dict) -> list[str]:
    """Every line of the batch's tracked text, under one passage that covers it all."""
    if not isinstance(body, dict) or set(body) != {"passage_id", "artifact_id"}:
        raise ValueError("the batch body must name one passage and one artifact")
    passage = sources.get(body["passage_id"]) or {}
    artifact = sources.get(body["artifact_id"]) or {}
    if (passage.get("record_type") != "passage" or artifact.get("record_type") != "artifact"
            or passage.get("artifact_id") != body["artifact_id"]
            or passage.get("artifact_sha256") != artifact.get("sha256")
            or artifact.get("storage") != "tracked"
            or not str(artifact.get("media_type") or "").startswith("text/plain")):
        raise ValueError("the batch body requires an exact tracked text artifact and passage")
    payload = frozen.path_under(root, artifact.get("path")).read_bytes()
    if frozen.digest(payload) != artifact.get("sha256") or len(payload) != artifact.get("byte_size"):
        raise ValueError("body artifact bytes have changed")
    if b"\r" in payload or not payload.endswith(b"\n"):
        raise ValueError("body artifact must be LF-terminated text")
    lines = payload.decode("utf-8")[:-1].split("\n")
    if passage.get("physical_line_ranges") != [[1, len(lines)]] or not all(lines):
        raise ValueError("body passage must cover every line of its artifact, none empty")
    return lines


def check_witness(table: dict, sources: dict, *, control: bool) -> None:
    if not isinstance(table, dict) or set(table) != WITNESS_FIELDS:
        raise ValueError("witness table has missing or unknown fields")
    artifact = sources.get(table["artifact_id"]) or {}
    edition = sources.get(table["edition_id"]) or {}
    if (artifact.get("record_type") != "artifact" or edition.get("record_type") != "edition"
            or artifact.get("edition_id") != table["edition_id"]
            or artifact.get("sha256") != table["artifact_sha256"]
            or edition.get("language") != "la"):
        raise ValueError("witness artifact identity is not current")
    if control and artifact.get("rights_status") != "public-domain":
        raise ValueError("the control must be a public-domain printing")
    if not control and {field: table[field] for field in ("edition_id", "artifact_id",
                                                          "artifact_sha256", "label")} != {
            field: frozen.CONTEXT[field] for field in ("edition_id", "artifact_id",
                                                       "artifact_sha256", "label")}:
        raise ValueError("the witness is not the accepted pre-1955 witness")
    for kind, identifier in (table["passages"] or {}).items():
        if kind not in {one.passage for one in EVIDENCE.values()}:
            raise ValueError(f"unknown witness passage kind {kind!r}")
        passage = sources.get(identifier) or {}
        if (passage.get("record_type") != "passage"
                or passage.get("artifact_id") != table["artifact_id"]
                or passage.get("artifact_sha256") != table["artifact_sha256"]):
            raise ValueError(f"witness passage {identifier!r} does not belong to this artifact")
        states = set(passage.get("states") or [])
        if kind == "page_images" and (not {"inspected", "verified"} <= states
                                      or not passage.get("verified_on")):
            raise ValueError("a page-image passage must record its inspected, verified reading")
        if kind == "text_layers" and ("acquired" not in states or states & {"inspected", "verified"}):
            raise ValueError("a text-layer passage must be recorded as acquired, not as read")


def check_second_control(root: Path, table: dict, sources: dict) -> list[str]:
    """A later public-domain printing, through a tracked extract of its Latin alone.

    The complete scan of such a book may be closed to republication. The control is
    therefore the extract, never the scan, and each line of it is one Latin text.
    """
    if not isinstance(table, dict) or set(table) != WITNESS_FIELDS:
        raise ValueError("the second control has missing or unknown fields")
    artifact = sources.get(table["artifact_id"]) or {}
    edition = sources.get(table["edition_id"]) or {}
    if (artifact.get("record_type") != "artifact" or edition.get("record_type") != "edition"
            or artifact.get("edition_id") != table["edition_id"]
            or artifact.get("sha256") != table["artifact_sha256"]
            or "la" not in str(edition.get("language") or "").split("-")):
        raise ValueError("the second control's artifact identity is not current")
    if artifact.get("rights_status") != "public-domain" or artifact.get("storage") != "tracked":
        raise ValueError("the second control must be a tracked public-domain extract")
    passages = table["passages"]
    if not isinstance(passages, dict) or set(passages) != {"page_images"}:
        raise ValueError("the second control may cite only a page-image reading")
    passage = sources.get(passages["page_images"]) or {}
    if (passage.get("record_type") != "passage"
            or passage.get("artifact_id") != table["artifact_id"]
            or passage.get("artifact_sha256") != table["artifact_sha256"]):
        raise ValueError("the second control's passage does not belong to its extract")
    if (not {"inspected", "verified"} <= set(passage.get("states") or [])
            or not passage.get("verified_on")):
        raise ValueError("the second control must record its inspected, verified reading")
    payload = frozen.path_under(root, artifact.get("path")).read_bytes()
    if frozen.digest(payload) != artifact.get("sha256"):
        raise ValueError("the second control's extract has changed")
    lines = payload.decode("utf-8").split("\n")
    covered = {number for first, last in passage.get("physical_line_ranges") or []
               for number in range(first, last + 1)}
    return [line if number in covered else "" for number, line in enumerate(lines, 1)]


def check_fields(row: object) -> None:
    """The fields a row may carry follow from its evidence class."""
    if not isinstance(row, dict):
        raise ValueError("an attested row has missing or unknown fields")
    kind = EVIDENCE.get(row.get("evidence"))
    required, optional = set(ENTRY_FIELDS), set(OPTIONAL_ENTRY_FIELDS)
    if kind and SECOND_CONTROL in kind.controls:
        required |= SECOND_CONTROL_FIELDS
        if kind.three_printings:
            required.add("readings")
        else:
            required.remove("control_place")
    if not required <= set(row) or set(row) - required - optional:
        raise ValueError("an attested row has missing or unknown fields")


def check_second_control_words(row: dict, text: str, lines: list[str]) -> None:
    """The extract holds the attested words; only the length of a conclusion may differ."""
    number = row["second_control_line"]
    if type(number) is not int or not 1 <= number <= len(lines) or not lines[number - 1]:
        raise ValueError("the second control's extract has no such line")
    held, printed = words(split(text, row["conclusion"])), words(lines[number - 1])
    if (printed[:len(held)] != held
            or any(word not in FORMULA_WORDS for word in printed[len(held):])
            or bool(row["conclusion"]) != bool(printed[len(held):])):
        raise ValueError("the second control does not print these words")


def holds(text: str, reading: str) -> bool:
    at, wanted = words(text), words(reading)
    return any(at[n:n + len(wanted)] == wanted for n in range(len(at) - len(wanted) + 1))


def check_readings(row: dict, text: str) -> None:
    """Three readings are on record, and the text follows the two that agree."""
    readings = row["readings"]
    if (not isinstance(readings, dict) or set(readings) != set(PRINTINGS)
            or not all(isinstance(one, str) and words(one) for one in readings.values())):
        raise ValueError("a row on three printings states the reading of each")
    found = {name: tuple(words(readings[name])) for name in PRINTINGS}
    alone = [name for name in PRINTINGS if list(found.values()).count(found[name]) == 1]
    if len(alone) != 1:
        raise ValueError("a row on three printings needs two that agree against one")
    if alone[0] == SECOND_CONTROL:
        raise ValueError("a reading only the second control has settles nothing")
    agreed = next(readings[name] for name in PRINTINGS if name != alone[0])
    if not holds(text, agreed) or holds(text, readings[alone[0]]):
        raise ValueError("the text must follow the two printings that agree")
    changed = any(fix.get("basis") == "two-controls" for fix in row.get("corrections") or [])
    if changed != (alone[0] == "witness"):
        raise ValueError("a two-controls correction belongs where the witness stands alone")


def check_words(row: dict, inherited: str, text: str) -> None:
    held, printed = split(inherited, row["inherited_conclusion"]), split(text, row["conclusion"])
    variants = row.get("variants") or []
    same = words(held) == words(printed)
    if same and variants:
        raise ValueError("a row whose words agree may not claim a variant")
    if not same:
        if row["evidence"] not in READ_IN_FULL or not variants:
            raise ValueError("different words need stated variants read on both page images")
        at, target = words(held), words(printed)
        for change in variants:
            if not isinstance(change, dict) or set(change) != {"inherited", "witness"}:
                raise ValueError("a variant states the inherited and the witness words")
            old, new = words(change["inherited"]), words(change["witness"])
            place = next((n for n in range(len(at) - len(old) + 1)
                          if at[n:n + len(old)] == old
                          and at[:n] + new == target[:n + len(new)]), None)
            if place is None:
                raise ValueError("a stated variant does not account for the difference in words")
            at = at[:place] + new + at[place + len(old):]
        if at != target:
            raise ValueError("the stated variants leave a difference in words unexplained")
    if (row["conclusion"] and row["inherited_conclusion"]
            and conclusion_kind(row["conclusion"]) != conclusion_kind(row["inherited_conclusion"])
            and row["evidence"] not in READ_IN_FULL):
        raise ValueError("a different concluding formula must be read on both page images")


def check_corrections(row: dict, text: str) -> list[str]:
    """Misprints set right from the control; each stays visible in the record."""
    said = []
    for fix in row.get("corrections") or []:
        if (not isinstance(fix, dict) or set(fix) != {"printed", "read", "basis"}
                or fix["basis"] not in {"control-page-image", "control-omits",
                                          "control-text", "concluding-formula", "pointing",
                                          "two-controls"}
                or fix["printed"] == fix["read"] or fix["read"] not in text):
            raise ValueError("a correction states what is printed, what is read, and its basis")
        if fix["basis"] == "control-page-image" and row["evidence"] == "typeset-and-scan-text":
            raise ValueError("a correction from the control's page image needs a page reading")
        if fix["basis"] == "control-omits" and row["evidence"] not in READ_IN_FULL:
            raise ValueError("a word only one printing has must be read on both page images")
        if fix["basis"] == "two-controls" and not EVIDENCE[row["evidence"]].three_printings:
            raise ValueError("a two-controls correction needs a reading of three printings")
        if fix["basis"] == "pointing" and words(fix["printed"]) != words(fix["read"]):
            raise ValueError("a pointing correction may not change a word")
        if fix["basis"] == "concluding-formula" and fix["read"] not in row["conclusion"]:
            raise ValueError("a formula correction may touch only the conclusion")
        kind = "witness-only words" if fix["basis"] == "control-omits" else "misprint"
        said.append(f"{kind} {fix['printed']!r} read as {fix['read']!r} ({fix['basis']})")
    return said


def provenance(row: dict, data: dict, form_name: str) -> dict:
    """The ordinary per-text decision row, derived once from the batch and the entry."""
    kind = EVIDENCE[row["evidence"]]
    witness = data["witness"]
    fixes = [f"correct {fix['printed']} to {fix['read']} ({fix['basis']})"
             for fix in row.get("corrections") or []]
    method = kind.public[0].upper() + kind.public[1:] + "."
    if row.get("spots_read"):
        method += " Read on the 1922 page image: " + ", ".join(row["spots_read"]) + "."
    if row.get("variants"):
        method += " Different from the 1962 wording: " + "; ".join(
            f"{one['witness']} for {one['inherited']}" for one in row["variants"]) + "."
    if kind.three_printings:
        said = row["readings"]
        method += (f" Bonn prints «{said['witness']}», the 1922 Tours missal «{said['control']}», "
                   f"the 1929 Schott missal «{said[SECOND_CONTROL]}».")
    if row.get("printed_under"):
        method += " Printed under " + row["printed_under"] + "."
    if row.get("note"):
        method += " " + row["note"]
    places = {"control": f"Tours Mame 1922, {row.get('control_place')}.",
              SECOND_CONTROL: f"Schott 1929, {row.get('second_control_place')}."}
    # Where the 1922 printing stands alone, only the later one shows the words published.
    basis = "1922" if kind.controls == ("control",) else "1929"
    return {
        "mass": row["mass"], "form": form_name, "proper": row["proper"], "course": row["course"],
        "cycle": row["cycle"], "occurrence": row["occurrence"], "text_sha256": row["text_sha256"],
        "provenance_status": "collated", "source_id": data["body"]["passage_id"],
        "source_date": f"Bonn 2004 reimpressio, conformed state c. 1954. Collated {data['collated_on']}.",
        "locator": f"{data['batch']} projection, line {row['line']}.",
        "relationship": "editorial-projection-exact-to-target",
        "verification_source_id": passages_for(witness, kind),
        "verification_locator": f"Bonn, {row['proper']}, {row['witness_place']}.",
        "transformations": [*data["transformations"], *fixes],
        "provenance_evidence": method,
        "provenance_authority": f"Review receipt {data['review']['path']}.",
        "provenance_confidence": kind.confidence,
        "publication_status": "permitted", "publication_basis": "public-domain",
        "surfaces": ["cli", "corpus-data", "download", "print", "public-git", "web"],
        "publication_source_ids": [data["body"]["artifact_id"],
                                   *(passages_for(data[name], kind) for name in kind.controls)],
        "publication_locator": " ".join(places[name] for name in kind.controls),
        "publication_evidence":
            f"The {basis} printing independently supplies these words. " + method,
    }


def check_receipt(root: Path, data: dict) -> dict:
    review = data["review"]
    if not isinstance(review, dict) or set(review) != {"path", "sha256"}:
        raise ValueError("an attestation batch requires one exact review receipt")
    path = frozen.path_under(root, review["path"])
    if not review["path"].startswith("src/sources/inventories/reviews/"):
        raise ValueError("the review receipt must belong to the source inventory")
    payload = path.read_bytes()
    if frozen.digest(payload) != review["sha256"]:
        raise ValueError("the review receipt has changed")
    receipt = tomllib.loads(payload.decode("utf-8"))
    fields = {"schema", "batch", "disposition", "independent", "reviewer", "method",
              "entries_sha256", "page_reads", "spot_reads", "sample"}
    if (set(receipt) != fields or receipt["schema"] != REVIEW_SCHEMA
            or receipt["batch"] != data["batch"]
            or receipt["disposition"] not in {"pending", "accepted"}):
        raise ValueError("the review receipt has invalid fields, schema, batch or disposition")
    if receipt["disposition"] == "accepted" and (
            receipt["independent"] is not True or not str(receipt["reviewer"]).strip()
            or not str(receipt["method"]).strip()):
        raise ValueError("an accepted review must name an independent reviewer and the method")
    sample = receipt["sample"]
    if (not isinstance(sample, dict) or set(sample) != {"selection", "rows", "misses"}
            or not isinstance(sample["rows"], list) or not isinstance(sample["misses"], list)):
        raise ValueError("the review must state its sample, and what the sample missed")
    if receipt["entries_sha256"] != digest_rows(data["entries"]):
        raise ValueError("the review does not pin the exact attested rows")
    return receipt


def load_batch(root: Path, path: Path, calendar: str, document: dict, sources: dict, *,
               row_problems, source_problems) -> tuple[list[dict], set[tuple]]:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    if set(data) - {SECOND_CONTROL} != TOP_FIELDS:
        raise ValueError("attestation batch has missing or unknown top-level fields")
    if (data["schema"] != SCHEMA or calendar != CALENDAR or data["calendar"] != CALENDAR
            or data["base_calendar"] != BASE or document.get("text_from") != BASE
            or path.name != f"{CALENDAR}{INFIX}{data['batch']}{SUFFIX}"):
        raise ValueError("attestation batch calendar, base, schema or name does not match")
    masses = data["masses"]
    if not isinstance(masses, list) or not masses or len(masses) != len(set(masses)):
        raise ValueError("an attestation batch must name its Masses once each")
    check_witness(data["witness"], sources, control=False)
    check_witness(data["control"], sources, control=True)
    second = (check_second_control(root, data[SECOND_CONTROL], sources)
              if SECOND_CONTROL in data else None)
    lines = body_lines(root, data["body"], sources)
    identifiers = [data["body"]["passage_id"], data["body"]["artifact_id"],
                   *sorted(data["witness"]["passages"].values()),
                   *sorted(data["control"]["passages"].values()),
                   *(sorted(data[SECOND_CONTROL]["passages"].values()) if second is not None else [])]
    if evidence_fingerprint(identifiers, sources) != data["evidence_sha256"]:
        raise ValueError("the attestation evidence graph has changed")
    receipt = check_receipt(root, data)
    held = owners(document, set(masses))
    seen, used, checked = set(), set(), []
    for row in data["entries"]:
        check_fields(row)
        identity, name = tuple(row[field] for field in COORDINATE), row_name(row)
        if identity not in held:
            raise ValueError(f"{name}: unknown owner")
        if identity in seen:
            raise ValueError(f"{name}: repeated owner")
        seen.add(identity)
        try:
            owner, form_name = held[identity]
            if frozen.digest(owner["text"].encode()) != row["base_text_sha256"]:
                raise ValueError("stale inherited body")
            if type(row["line"]) is not int or not 1 <= row["line"] <= len(lines) or row["line"] in used:
                raise ValueError("the body line is missing or already used")
            used.add(row["line"])
            text = lines[row["line"] - 1]
            if frozen.digest(text.encode()) != row["text_sha256"]:
                raise ValueError("the attested body does not match its hash")
            kind = EVIDENCE.get(row["evidence"])
            if kind is None:
                raise ValueError(f"unknown evidence class {row['evidence']!r}")
            if SECOND_CONTROL in kind.controls and second is None:
                raise ValueError("the evidence class needs a second control in this batch")
            if not all(passages_for(data[name], kind) for name in ("witness", *kind.controls)):
                raise ValueError("the evidence class has no source passage in both printings")
            if kind.receipt and name not in receipt[kind.receipt]:
                raise ValueError(f"the review does not record this row among its {kind.receipt}")
            if bool(row.get("spots_read")) != (kind.receipt == "spot_reads"):
                raise ValueError("spots_read belongs to the spots-read class, and to it alone")
            if not all(PLACE.fullmatch(str(row[field])) for field in row if field.endswith("_place")):
                raise ValueError("a printed place names the printed page, PDF page and column")
            check_words(row, owner["text"], text)
            check_corrections(row, text)
            if SECOND_CONTROL in kind.controls:
                check_second_control_words(row, text, second)
            if kind.three_printings:
                check_readings(row, text)
            decision = provenance(row, data, form_name)
            errors = [*row_problems("target body", decision),
                      *source_problems("target body", decision, sources)]
            if errors:
                raise ValueError("; ".join(errors))
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from None
        checked.append(dict(row, text=text, provenance=decision,
                            context=context_for(data["witness"], row["evidence"])))
    if used != set(range(1, len(lines) + 1)):
        raise ValueError("a line of the body artifact belongs to no attested row")
    frozen_owners = {(mass, "main", role, "", "", 1) for _, _, cohort in frozen.COHORTS
                     for mass, roles in cohort.items() for role in roles}
    if seen & frozen_owners:
        raise ValueError("a row repeats an owner of a frozen cohort")
    for row in data["unresolved"]:
        if not isinstance(row, dict) or set(row) != UNRESOLVED_FIELDS:
            raise ValueError("an unresolved row has missing or unknown fields")
        identity, name = tuple(row[field] for field in COORDINATE), row_name(row)
        if identity not in held or identity in seen:
            raise ValueError(f"{name}: unresolved row is unknown or repeats an owner")
        seen.add(identity)
        if frozen.digest(held[identity][0]["text"].encode()) != row["base_text_sha256"]:
            raise ValueError(f"{name}: stale inherited body")
        if row["reason"] not in UNRESOLVED_REASONS or not str(row["detail"]).strip():
            raise ValueError(f"{name}: an unresolved row needs a known reason and its detail")
    missing = sorted(set(held) - seen - frozen_owners)
    if missing:
        raise ValueError(f"{len(missing)} bodies are neither attested nor unresolved, first {missing[0]}")
    names = {row_name(row) for row in data["entries"]}
    recorded = [*receipt["page_reads"], *receipt["spot_reads"], *receipt["sample"]["rows"]]
    if set(recorded) - names:
        raise ValueError("the review records a row this batch does not attest")
    return (checked if receipt["disposition"] == "accepted" else []), {
        (mass,) for mass in masses}


def batch_paths(calendar_root: Path, calendar: str) -> list[Path]:
    return sorted((calendar_root.parent / "inventories").glob(f"{calendar}{INFIX}*{SUFFIX}"))


def load(root: Path, calendar_root: Path, calendar: str, document: dict, sources: dict, *,
         row_problems, source_problems) -> tuple[list[dict], list[str]]:
    """Accepted rows of every batch, or no rows at all and the reasons."""
    admitted, problems, claimed = [], [], set()
    for path in batch_paths(calendar_root, calendar):
        try:
            rows, masses = load_batch(root, path, calendar, document, sources,
                                      row_problems=row_problems, source_problems=source_problems)
            if claimed & masses:
                raise ValueError("a Mass belongs to two attestation batches")
            claimed |= masses
            admitted.extend(rows)
        except (OSError, ValueError, TypeError, KeyError, AttributeError,
                tomllib.TOMLDecodeError) as error:
            problems.append(f"{path}: {error}")
    return ([], problems) if problems else (admitted, [])


def moved_structure(structure: dict, old: str, new: str) -> dict | None:
    """The stanzas and rubrics of `old`, set at the same words of `new`.

    A witness changes the spelling, accents and points of an inherited text, so
    the places counted in the old text no longer fit. The words are the same and
    in the same order; each place is therefore found again by its word. Where
    that cannot be done exactly, there is no answer.
    """
    if structure.get("text_sha256") != hashlib.sha256(old.encode("utf-8")).hexdigest():
        return structure  # already wrong for the inherited text: leave it for the check to refuse
    before, after = (list(re.finditer(r"[^\W\d_]+", text)) for text in (old, new))
    if words(old) != words(new) or len(before) != len(after):
        return None
    result = copy.deepcopy(structure)
    for kind, field in (("stanzas", "opens"), ("actions", "text")):
        for place in result.get(kind) or []:
            number = sum(match.start() < place["offset"] for match in before)
            if number == len(before):
                return None
            if kind == "stanzas":
                start = after[number].start() if number else 0
                size = len(place[field].split())
                found = " ".join(new[start:].split()[:size])
                if words(found) != words(place[field]):
                    return None
                place[field] = found
            else:
                start = after[number].start() - (before[number].start() - place["offset"])
                if start < 0 or not new.startswith(place[field], start):
                    return None
            place["offset"] = start
    result["text_sha256"] = hashlib.sha256(new.encode("utf-8")).hexdigest()
    result["checked"] += (" The words of this calendar's own witness are the same; "
                          "the places are set at the same words of its text.")
    return result


def apply(document: dict, rows: list[dict], *, copied: bool = False) -> dict:
    """Set each attested body, on a copy unless the caller already made one."""
    if not rows:
        return document
    result = document if copied else copy.deepcopy(document)
    held = owners(result, {row["mass"] for row in rows})
    for row in rows:
        owner = held[tuple(row[field] for field in COORDINATE)][0]
        old = owner.get("text")
        if isinstance(old, str) and words(old) == words(row["text"]):
            # English made from the inherited text still answers these words.
            owner["_same_words_as_sha256"] = hashlib.sha256(old.encode("utf-8")).hexdigest()
        structure = owner.get("text_structure")
        if structure and isinstance(old, str) and old != row["text"]:
            moved = moved_structure(structure, old, row["text"])
            if moved:
                owner["text_structure"] = moved
            elif not structure.get("actions"):
                del owner["text_structure"]
            # A rubric that finds no place stays unmoved, and the check refuses
            # the text: without its mark it would read as words to be said.
        owner["text"] = row["text"]
        owner["_target_witness_context"] = dict(row["context"])
    return result
