"""Reproducible successor of the finite oration-conclusion authority (v6 -> v7).

v7 keeps every word, body, proof, translation and formula v6 pins. It follows two kinds of change only:

  * the one record in REPLACED_FILES, whose hash 35 source controls hold as a whole file; and
  * places. A row pinned by its place in a list is found again by its identity (Mass, form, proper, cycle and
    occurrence, or the rite's id), and a prayer said as a rite of its own by its place in its Mass. The row itself must
    be the row v6 pinned, hash for hash.

Every other difference stops the build, and all of them are listed by record. The result depends only on v6 and the
current sources, so the builder can be run again whenever rows are added elsewhere.

Usage (repository root), with this file's path:
  python3 build_authority_v7.py          write the authority, its receipts, the Python pins and the browser's readings
  python3 build_authority_v7.py --check  verify only
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "workflows/reviews/gap-campaign-2026-11-14/oration-conclusions"))
import build_authority_v5 as v5  # noqa: E402
import _oration_display_readings as display  # noqa: E402  (v5 puts scripts/ on the path)

endings, supplement, sha, dump = v5.endings, v5.supplement, v5.sha, v5.dump
RECORDED_ON = "2026-12-24"
HERE = "workflows/reviews/missal-source-corrections-2026-12-24/oration-conclusions"
BUILDER = f"{HERE}/build_authority_v7.py"
AUTH = "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions"
V6_PATH, V6_SHA256 = f"{AUTH}/authority-v6.json", "b8ade886ea495177020f0ff9d97c87a7212a3bc113f2dd154c25defe3cb45ea7"
V7_PATH = f"{AUTH}/authority-v7.json"
ED_V4, ED_V4_SHA256 = f"{v5.ED}/authority-v4.json", "6dc4a768ea27dfc1ed53b4517f502bb8f719e234e85ee58f6aeadd33cc04d13c"
ED_V5, ED_REVIEW = f"{v5.ED}/authority-v5.json", f"{v5.ED}/source-corrections-v7-ending-successor-review.json"
RECEIPT, ADOPTION = f"{HERE}/v7-successor-receipt.json", f"{AUTH}/root-adoption-v7.json"
PY, JS = v5.PY, v5.JS
DISPLAY_PY = "scripts/_oration_display_readings.py"
LISTS = ("scripts/_browser_data.py", "scripts/_corpus_index.py")
TRANSLATIONS = "src/sources/inventories/roman-1962-proper-translations-v1.toml"
PROOFS = "src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml"
# Path -> the only line allowed to differ, as v6's hash knew it, and the reason.
REPLACED_FILES = {
    "src/sources/works/gaspar-lefebvre/daily-missal-with-vespers/work.toml": {
        "line": 'locus_pattern = "[a-z0-9-]+(/(collect|secret|postcommunion))?"',
        "reason": "The work record's locus pattern now also names the sung propers, so that passages of this missal can "
                  "name an Introit or an Alleluia. No other line of the record differs, and no witness, page or word does.",
    },
}


class Sources:
    """The current records, by identity as well as by place; what differs is collected, not raised."""

    def __init__(self):
        self.ctx = v5.Context()
        self.rows, self.hashes, self.drift = {}, {}, []

    def by_identity(self, calendar, kind, path, field):
        """Each row of a list with its place, by the prayer it belongs to."""
        key = (calendar, kind, path, field)
        if key not in self.rows:
            document, owner = self.ctx.document(calendar), self.ctx.owner
            masses, found = self.ctx.masses[calendar], {}
            for place, row in enumerate(self.ctx.parsed(path)[1][field]):
                if kind == "translation-binding":
                    try:
                        identity = owner.translation_record_identity(row, document)
                    except (ValueError, KeyError):
                        continue  # not a row any target can own; a missing target is reported where it is looked for
                else:
                    mass = masses.get(row["mass"])
                    if mass is None:
                        continue
                    identity = (row["mass"], owner.form_id_for_label(mass, row.get("form", "")), row["proper"],
                                row.get("cycle") or "all", row["occurrence"])
                found.setdefault(tuple(identity), []).append((place, row))
            self.rows[key] = found
        return self.rows[key]

    def file_hash(self, path):
        if path not in self.hashes:
            self.hashes[path] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        return self.hashes[path]

    def whole_file(self, name, control):
        """The current hash of a pinned file, or None if it may not be followed."""
        path = control["path"]
        try:
            current = self.file_hash(path)
        except OSError as error:
            self.drift.append(f"{name}: {path}: {error.strerror}")
            return None
        if current == control["sha256"]:
            return current
        allowed = REPLACED_FILES.get(path)
        if allowed:
            field = allowed["line"].split(" = ")[0]
            before, count = re.subn(rf"^{field} = .*$", lambda _m: allowed["line"], (ROOT / path).read_text(encoding="utf-8"), flags=re.M)
            if count == 1 and sha(before) == control["sha256"]:
                return current
        self.drift.append(f"{name}: {path} changed")
        return None

    def row(self, name, control, calendar, target):
        """The pointer at which the pinned row now stands, or None."""
        path, pointer, kind = control["path"], control["json_pointer"], control.get("kind")
        try:
            document = self.ctx.parsed(path)[1]
            listed = re.fullmatch(r"/(\w+)/\d+", pointer)
            if listed and kind in ("translation-binding", "latin-proof"):
                found = self.by_identity(calendar, kind, path, listed[1]).get(tuple(target), [])
            elif listed and kind == "finite-proper-rite-frame":
                found = [(place, row) for place, row in enumerate(document[listed[1]]) if row.get("id") == "oratio-super-populum"]
            else:
                found, listed = [(None, supplement.pointer(document, pointer))], None
        except (OSError, KeyError, ValueError) as error:
            self.drift.append(f"{name}: {path}{pointer}: {error}")
            return None
        if len(found) != 1:
            self.drift.append(f"{name}: {len(found)} rows of kind {kind} in {path}, one expected")
            return None
        place, row = found[0]
        if sha(endings.canonical(row)) != control["sha256"]:
            self.drift.append(f"{name}: its {kind} row in {path} changed")
            return None
        return pointer if listed is None else f"/{listed[1]}/{place}"


def follow_controls(sources, name, value, calendar, target, changes, where=""):
    """Check every durable pin under `value`, and follow a replaced file or a moved row."""
    if isinstance(value, list):
        for index, item in enumerate(value):
            follow_controls(sources, name, item, calendar, target, changes, f"{where}[{index}]")
        return
    if not isinstance(value, dict):
        return
    path = value.get("path")
    # A pin under .scratch names working evidence of the review, which the repository never held.
    if isinstance(path, str) and isinstance(value.get("sha256"), str) and path.startswith(("src/", "workflows/")):
        field, new = ("json_pointer", sources.row(name, value, calendar, target)) if "json_pointer" in value else ("sha256", sources.whole_file(name, value))
        if new is not None and new != value[field]:
            changes.append({"field": f"{where}.{field}".lstrip("."), "path": path, "kind": value.get("kind"), "old": value[field], "new": new})
            value[field] = new
    for key, item in value.items():
        follow_controls(sources, name, item, calendar, target, changes, f"{where}.{key}")


def follow_supplemental(sources, name, row, changes):
    calendar, target = row["calendar"], row["target"]
    ctx = sources.ctx
    document = ctx.document(calendar)
    masses = ctx.masses[calendar]
    try:
        proper = supplement.direct_source(ctx.owner, document, masses, target)
    except ValueError as error:
        sources.drift.append(f"{name}: {error}")
        return
    if any(native["proper_sha256"] != sha(proper) for native in row["languages"].values()):
        sources.drift.append(f"{name}: its record in the calendar changed")
        return
    follow_controls(sources, name, row["languages"], calendar, target, changes, "languages")
    context = row["public"]["context"]
    if "source_index" in context:
        place = next(index for index, (_, held) in enumerate(ctx.owner.propers_of(masses[target[0]])) if held is proper)
        if place != context["source_index"]:
            changes.append({"field": "public.context.source_index", "old": context["source_index"], "new": place})
            context["source_index"] = place
            public = sha(row["public"])
            changes.append({"field": "public_sha256", "old": row["public_sha256"], "new": public})
            row["public_sha256"] = public


def check_native(sources, name, row):
    """These records hold no place; only their hashes are compared."""
    calendar, key = "roman-1962", tuple(row["target"])
    sources.ctx.document(calendar)
    latin = [r["text"] for r in sources.ctx.masses[calendar].get(key[0], {}).get("propers", []) if r.get("name") == key[2] and r.get("text")]
    if len(latin) != 1 or sha(latin[0]) != row["latin_sha256"]:
        sources.drift.append(f"{name}: its Latin in the calendar changed")
    for kind, path, field in (("translation-binding", TRANSLATIONS, "binding_sha256"), ("latin-proof", PROOFS, "latin_proof_sha256")):
        found = sources.by_identity(calendar, kind, path, "entries").get(key, [])
        if len(found) != 1 or sha(found[0][1]) != row[field]:
            sources.drift.append(f"{name}: its {kind} row in {path} changed")


def pinned(path, digest):
    raw = (ROOT / path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit(f"{path} changed")
    return json.loads(raw)


def build():
    data, sources, record_changes = pinned(V6_PATH, V6_SHA256), Sources(), []
    for section in ("records", "supplemental_records"):
        for row in data[section]:
            calendar, changes = row.get("calendar", "roman-1962"), []
            name = " / ".join(map(str, (calendar, *row["target"])))
            if section == "records":
                check_native(sources, name, row)
            else:
                follow_supplemental(sources, name, row, changes)
            if changes:
                record_changes.append({"calendar": calendar, "section": section, "target": row["target"], "changes": changes})
    for section, value in data.items():
        if section not in ("records", "supplemental_records", "successor"):
            moved = []
            follow_controls(sources, section, value, "", (), moved, section)
            sources.drift += [f"{section}: {one['path']} changed" for one in moved]
    if sources.drift:
        raise SystemExit(f"{len(sources.drift)} differences that v7 may not follow:\n  " + "\n  ".join(sources.drift))
    replaced = [{"path": path, "sha256": sources.file_hash(path), "reason": one["reason"]} for path, one in REPLACED_FILES.items()]
    data["successor"] = {
        "of": {"path": V6_PATH, "sha256": V6_SHA256},
        "recorded_on": RECORDED_ON,
        "scope": "v6 scope unchanged. Only the hash of the declared source file and the places of otherwise identical rows are brought up to date; every other record and field is byte-equivalent.",
        "builder": BUILDER,
        "receipt": RECEIPT,
    }
    text = dump(data)
    digest = hashlib.sha256(text.encode()).hexdigest()

    ed = pinned(ED_V4, ED_V4_SHA256)
    redescribed = {endings.canonical(c["target"]) for c in record_changes if any(one["field"] == "public_sha256" for one in c["changes"])}
    if any(endings.canonical(rec["target"]) in redescribed for rec in ed["records"]):
        raise SystemExit("a display-corrected record changed; the editorial authority needs a new review, not a successor")
    review_text = dump({
        "schema": "triptych-finite-display-ending-successor-review/v1",
        "scope": "The three display corrections already adopted; ending authority v7 changes no public descriptor of theirs.",
        "predecessor_ending_authority_sha256": V6_SHA256,
        "successor_ending_authority": {"path": V7_PATH, "sha256": digest},
        "predecessor_editorial_authority": {"path": ED_V4, "sha256": ED_V4_SHA256},
        "changed_ending_records": [{"calendar": c["calendar"], "target": c["target"]} for c in record_changes],
        "unchanged_display_records": ed["records"],
        "recorded_on": RECORDED_ON,
        "builder": BUILDER,
    })
    ed["ending_authority_sha256"] = digest
    ed["ending_authority_successor_review"] = {"path": ED_REVIEW, "sha256": hashlib.sha256(review_text.encode()).hexdigest()}
    ed_text = dump(ed)
    ed_digest = hashlib.sha256(ed_text.encode()).hexdigest()

    pins = {}
    for path, authority, value in ((PY, V7_PATH, digest), (DISPLAY_PY, ED_V5, ed_digest)):
        source = (ROOT / path).read_text(encoding="utf-8")
        for field, new in (("AUTHORITY_PATH", authority), ("AUTHORITY_SHA256", value)):
            source, count = re.subn(rf'^{field} = ".*"$', f'{field} = "{new}"', source, count=1, flags=re.M)
            if count != 1:
                raise SystemExit(f"{path}: {field} not found")
        pins[path] = source
    display.AUTHORITY_SHA256 = ed_digest
    display.authority = lambda _repository: (ed, {tuple(row["target"]): row for row in ed["records"]})
    pins[JS], count = re.subn(r"  // BEGIN GENERATED DISPLAY READINGS.*?  // END GENERATED DISPLAY READINGS",
                              lambda _m: display.browser_section(ROOT), (ROOT / JS).read_text(encoding="utf-8"), count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"{JS}: generated readings not found")
    for path in LISTS:
        source = (ROOT / path).read_text(encoding="utf-8")
        if V7_PATH not in source:
            source, count = re.subn(r"^(\s*)(['\"])" + re.escape(V6_PATH) + r"\2,\n",
                                    lambda m: m.group(0) + f"{m.group(1)}{m.group(2)}{V7_PATH}{m.group(2)},\n", source, count=1, flags=re.M)
            if count != 1:
                raise SystemExit(f"{path}: authority list not found")
        pins[path] = source
    receipt_text = dump({
        "schema": "triptych-oration-conclusion-authority-successor-receipt/v1",
        "recorded_on": RECORDED_ON,
        "text_free": "Hashes, identities, places and reasons only; no prayer wording.",
        "predecessor": {"path": V6_PATH, "sha256": V6_SHA256},
        "successor": {"path": V7_PATH, "sha256": digest},
        "editorial_display_successor": {"predecessor": {"path": ED_V4, "sha256": ED_V4_SHA256}, "successor": {"path": ED_V5, "sha256": ed_digest},
                                        "review": {"path": ED_REVIEW, "sha256": ed["ending_authority_successor_review"]["sha256"]}},
        "builder": BUILDER,
        "replaced_files": replaced,
        "changed_records": record_changes,
    })
    adoption = dump({
        "schema": "triptych-oration-conclusion-successor-activation/v1",
        "date": RECORDED_ON,
        "independent_review": "None is claimed. The builder compares every pinned record with v6 and stops at any difference other than the declared file and the places of identical rows.",
        "authority": {"path": V7_PATH, "sha256": digest, "predecessor": {"path": V6_PATH, "sha256": V6_SHA256}},
        "editorial_display_authority": {"path": ED_V5, "sha256": ed_digest},
        "receipt": {"path": RECEIPT, "sha256": hashlib.sha256(receipt_text.encode()).hexdigest()},
        "limits": ["No prayer, proof, translation or formula changes; v6's scope and execution rules are unchanged.",
                   "The corrected spellings in " + JS + " are generated from the editorial display authority; the publishing gate refuses any other."],
    })
    return {V7_PATH: text, ED_REVIEW: review_text, ED_V5: ed_text, **pins, RECEIPT: receipt_text, ADOPTION: adoption}, digest, record_changes


def main():
    outputs, digest, changes = build()
    fields = [one["field"] for record in changes for one in record["changes"]]
    summary = (f"v7 {digest}; {len(changes)} records followed: {sum(f.endswith('.sha256') for f in fields)} file hashes, "
               f"{sum(f.endswith('.json_pointer') for f in fields)} moved rows, {sum(f.endswith('source_index') for f in fields)} moved prayers")
    stale = [p for p, text in outputs.items() if not (ROOT / p).exists() or (ROOT / p).read_text(encoding="utf-8") != text]
    if "--check" in sys.argv[1:]:
        if stale:
            raise SystemExit("stale: " + ", ".join(stale))
        print(f"{summary}; current; loaders accept {v5.validate()}")
        return
    for path, text in outputs.items():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / path).write_text(text, encoding="utf-8")
    print(f"{summary}; wrote {len(stale)} files; loaders accept {v5.validate()}")


if __name__ == "__main__":
    main()
