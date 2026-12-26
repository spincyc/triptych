"""Reproducible successor of the finite oration-conclusion authority (v5 -> v6).

The source corrections of 2026-12-23 change the words or the source rows of a few prayers whose hashes v5 pins. v6
keeps v5's scope and every other record. For exactly the records named in DECLARED it recomputes the pinned hashes and
cue offsets from the current source records, with the v5 builder's own functions. Any other drift is refused.

Usage (repository root), with this file's path:
  python3 build_authority_v6.py          write the authority, its receipts, the Python pins and the browser's readings
  python3 build_authority_v6.py --check  verify only
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "workflows/reviews/gap-campaign-2026-11-14/oration-conclusions"))
import build_authority_v5 as v5  # noqa: E402
import _oration_display_readings as display  # noqa: E402  (v5 puts scripts/ on the path)

endings, sha, dump = v5.endings, v5.sha, v5.dump
HERE = "workflows/reviews/missal-source-corrections-2026-12-23/oration-conclusions"
AUTH = "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions"
V5_PATH, V5_SHA256 = f"{AUTH}/authority-v5.json", "e531d4070207cf28bb168ac35c7d604b129e6908b43711e8b686477362b6ffaa"
V6_PATH = f"{AUTH}/authority-v6.json"
ED_V3, ED_V3_SHA256 = f"{v5.ED}/authority-v3.json", "ad5dec69a0a3cf74b728c0cd56a8ece57c3a87cc07821b758d7eb80c0394f13c"
ED_V4, ED_REVIEW = f"{v5.ED}/authority-v4.json", f"{v5.ED}/source-corrections-v6-ending-successor-review.json"
RECEIPT, ADOPTION = f"{HERE}/v6-successor-receipt.json", f"{AUTH}/root-adoption-v6.json"
PY, JS = v5.PY, v5.JS
DISPLAY_PY = "scripts/_oration_display_readings.py"
LISTS = ("scripts/_browser_data.py", "scripts/_corpus_index.py")
_EN = "English transcription corrected to its page image, 2026-12-23"
_WITNESS = "English witness replaced, 2026-12-23; the Latin record executed here is unchanged"
_LA = "Latin capital corrected to the 1962 page image, 2026-12-23 (concordes); length and cue position unchanged"
DECLARED = {
    ("roman-1962", "exaltatione-s-crucis", "main", "Postcommunion", "all", 1): _EN,
    ("roman-1962", "s-stephani-regis-confessoris", "main", "Postcommunion", "all", 1): _EN,
    ("roman-1962", "octava-nativitatis-domini", "main", "Collect", "all", 1): _EN,
    ("roman-1962", "commemoratione-omnium-fidelium-defunctorum", "third", "Postcommunion", "all", 1): _EN,
    ("roman-1962", "comm-beatae-mariae-virginis-monte-carmelo", "main", "Postcommunion", "all", 1): _LA,
}


def recompute_native(ctx, row, changes):
    """The v5 function, for a body whose Latin changed in one letter's case only."""
    key = tuple(row["target"])
    latin = next(r["text"] for r in ctx.masses["roman-1962"][key[0]].get("propers", []) if r.get("name") == key[2] and r.get("text"))
    old = row["latin_sha256"]
    if sha(latin) != old:
        restored = latin.replace("concordes", "Concordes", 1)
        if DECLARED[("roman-1962", *key)] != _LA or sha(restored) != old or len(restored) != len(latin):
            raise SystemExit(f"{key}: Latin body changed beyond the declared capital; latin_cue_start needs review")
        row["latin_sha256"] = sha(latin)
    v5.recompute_native(ctx, row, changes)
    if row["latin_sha256"] != old:
        changes.append({"field": "latin_sha256", "old": old, "new": row["latin_sha256"]})


def build():
    ctx = v5.Context()
    ctx.document("roman-1962")
    raw = (ROOT / V5_PATH).read_bytes()
    if hashlib.sha256(raw).hexdigest() != V5_SHA256:
        raise SystemExit("authority-v5 changed")
    data = json.loads(raw)
    seen, record_changes = set(), []
    for section, recompute in (("records", recompute_native), ("supplemental_records", v5.recompute_supplemental)):
        for row in data[section]:
            key = (row.get("calendar", "roman-1962"), *row["target"])
            if key in DECLARED:
                changes = []
                recompute(ctx, row, changes)
                record_changes.append({"calendar": key[0], "section": section, "target": row["target"], "justification": DECLARED[key], "changes": changes})
                seen.add(key)
    if set(DECLARED) - seen:
        raise SystemExit(f"declared records absent from v5: {sorted(set(DECLARED) - seen)}")
    data["successor"] = {
        "of": {"path": V5_PATH, "sha256": V5_SHA256},
        "recorded_on": "2026-12-23",
        "scope": "v5 scope unchanged. Exactly the declared records are recomputed from the current source records; every other record and field is byte-equivalent.",
        "builder": f"{HERE}/build_authority_v6.py",
        "receipt": RECEIPT,
    }
    text = dump(data)
    digest = hashlib.sha256(text.encode()).hexdigest()

    ed_raw = (ROOT / ED_V3).read_bytes()
    if hashlib.sha256(ed_raw).hexdigest() != ED_V3_SHA256:
        raise SystemExit("editorial authority v3 changed")
    ed = json.loads(ed_raw)
    changed = {endings.canonical(c["target"]) for c in record_changes}
    if any(endings.canonical(rec["target"]) in changed for rec in ed["records"]):
        raise SystemExit("a display-corrected record changed; the editorial authority needs a new review, not a successor")
    review_text = dump({
        "schema": "triptych-finite-display-ending-successor-review/v1",
        "scope": "The three display corrections already adopted; ending authority v6 changes none of their records.",
        "predecessor_ending_authority_sha256": V5_SHA256,
        "successor_ending_authority": {"path": V6_PATH, "sha256": digest},
        "predecessor_editorial_authority": {"path": ED_V3, "sha256": ED_V3_SHA256},
        "changed_ending_records": [{"calendar": c["calendar"], "target": c["target"]} for c in record_changes],
        "unchanged_display_records": ed["records"],
        "recorded_on": "2026-12-23",
        "builder": f"{HERE}/build_authority_v6.py",
    })
    ed["ending_authority_sha256"] = digest
    ed["ending_authority_successor_review"] = {"path": ED_REVIEW, "sha256": hashlib.sha256(review_text.encode()).hexdigest()}
    ed_text = dump(ed)
    ed_digest = hashlib.sha256(ed_text.encode()).hexdigest()

    py = (ROOT / PY).read_text(encoding="utf-8")
    py = re.sub(r'^AUTHORITY_PATH = ".*"$', f'AUTHORITY_PATH = "{V6_PATH}"', py, count=1, flags=re.M)
    py = re.sub(r'^AUTHORITY_SHA256 = ".*"$', f'AUTHORITY_SHA256 = "{digest}"', py, count=1, flags=re.M)
    display_py = (ROOT / DISPLAY_PY).read_text(encoding="utf-8")
    display_py = re.sub(r'^AUTHORITY_PATH = ".*"$', f'AUTHORITY_PATH = "{ED_V4}"', display_py, count=1, flags=re.M)
    display_py = re.sub(r'^AUTHORITY_SHA256 = ".*"$', f'AUTHORITY_SHA256 = "{ed_digest}"', display_py, count=1, flags=re.M)
    display.AUTHORITY_SHA256 = ed_digest
    display.authority = lambda _repository: (ed, {tuple(row["target"]): row for row in ed["records"]})
    js, count = re.subn(r"  // BEGIN GENERATED DISPLAY READINGS.*?  // END GENERATED DISPLAY READINGS",
                        lambda _m: display.browser_section(ROOT), (ROOT / JS).read_text(encoding="utf-8"), count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"{JS}: generated readings not found")
    lists = {}
    for path in LISTS:
        source = (ROOT / path).read_text(encoding="utf-8")
        if V6_PATH not in source:
            source, count = re.subn(r"^(\s*)(['\"])" + re.escape(V5_PATH) + r"\2,\n",
                                    lambda m: m.group(0) + f"{m.group(1)}{m.group(2)}{V6_PATH}{m.group(2)},\n", source, count=1, flags=re.M)
            if count != 1:
                raise SystemExit(f"{path}: authority list not found")
        lists[path] = source
    receipt_text = dump({
        "schema": "triptych-oration-conclusion-authority-successor-receipt/v1",
        "recorded_on": "2026-12-23",
        "text_free": "Hashes, identities and reasons only; no prayer wording.",
        "predecessor": {"path": V5_PATH, "sha256": V5_SHA256},
        "successor": {"path": V6_PATH, "sha256": digest},
        "editorial_display_successor": {"predecessor": {"path": ED_V3, "sha256": ED_V3_SHA256}, "successor": {"path": ED_V4, "sha256": ed_digest},
                                        "review": {"path": ED_REVIEW, "sha256": ed["ending_authority_successor_review"]["sha256"]}},
        "builder": f"{HERE}/build_authority_v6.py",
        "changed_records": record_changes,
    })
    adoption = dump({
        "schema": "triptych-oration-conclusion-successor-activation/v1",
        "date": "2026-12-23",
        "independent_review": "None is claimed. The builder's loaders check that every undeclared record is unchanged; the five declared records follow source corrections recorded with their page images in the two 1962 proper inventories.",
        "authority": {"path": V6_PATH, "sha256": digest, "predecessor": {"path": V5_PATH, "sha256": V5_SHA256}},
        "editorial_display_authority": {"path": ED_V4, "sha256": ed_digest},
        "receipt": {"path": RECEIPT, "sha256": hashlib.sha256(receipt_text.encode()).hexdigest()},
        "limits": ["No record outside the declared set changes; v5's scope, formulas and execution rules are unchanged.",
                   "The corrected spellings in " + JS + " are generated from the editorial display authority; the publishing gate refuses any other."],
    })
    outputs = {V6_PATH: text, ED_REVIEW: review_text, ED_V4: ed_text, PY: py, DISPLAY_PY: display_py, JS: js, **lists, RECEIPT: receipt_text, ADOPTION: adoption}
    return outputs, digest, record_changes


def main():
    outputs, digest, changes = build()
    stale = [p for p, text in outputs.items() if not (ROOT / p).exists() or (ROOT / p).read_text(encoding="utf-8") != text]
    if "--check" in sys.argv[1:]:
        if stale:
            raise SystemExit("stale: " + ", ".join(stale))
        print(f"v6 {digest} current; {len(changes)} declared records; loaders accept {v5.validate()}")
        return
    for path, text in outputs.items():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / path).write_text(text, encoding="utf-8")
    print(f"wrote {len(stale)} files; v6 {digest}; {len(changes)} declared records; loaders accept {v5.validate()}")


if __name__ == "__main__":
    main()
