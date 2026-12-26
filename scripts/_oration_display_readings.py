"""The reviewed English misprints whose reading text differs from the page.

The browser holds only each edit and its note. The finite authority, the exact
bodies it was reviewed on and every resulting text are checked here, before
publication and in the tests, so a reader never downloads or runs the checks.
"""
from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path

import _oration_endings as endings

AUTHORITY_PATH = "workflows/reviews/missal-reader-resume-2026-11-12/english-editorial-readings/authority-v5.json"
AUTHORITY_SHA256 = "04d8b0b39c2d586328525bc8ffd829601c1ab016a6c3b1f9bf3982083b81f9ca"
METHOD_ID = "roman-1962-finite-english-editorial-readings-20261112"
BROWSER_PATH = "src/web/browser/liturgy/oration-conclusions.js"


def require(condition, message):
    if not condition:
        raise ValueError("oration display reading: " + message)


@lru_cache(maxsize=2)
def authority(repository):
    """The adopted authority, by target. It is void under another ending authority."""
    raw = (Path(repository) / AUTHORITY_PATH).read_bytes()
    require(endings.sha(raw) == AUTHORITY_SHA256, "authority changed; a successor requires review")
    value = json.loads(raw)
    require(value.get("schema") == "triptych-finite-english-editorial-readings/v1" and value.get("method_id") == METHOD_ID, "unknown authority")
    require(value["ending_authority_sha256"] == endings.AUTHORITY_SHA256 and value["ending_method_id"] == endings.METHOD_ID, "reviewed under another ending authority")
    rows = {tuple(row["target"]): row for row in value["records"]}
    require(len(rows) == len(value["records"]) > 0, "duplicate or missing target")
    return value, rows


def browser_section(repository):
    """The edits the browser applies, exactly as its source must spell them."""
    value, rows = authority(repository)
    readings = {endings.canonical(list(target)): {
        "source_id": row["source_id"], "cue_start": row["cue_start"],
        **{key: row["operation"][key] for key in ("start", "end", "old", "new")},
        "annotation": row["annotation"],
    } for target, row in rows.items()}
    return ("  // BEGIN GENERATED DISPLAY READINGS\n"
            f"  const DISPLAY_AUTHORITY_SHA256 = {json.dumps(AUTHORITY_SHA256)};\n"
            f"  const DISPLAY_METHOD_ID = {json.dumps(METHOD_ID)};\n"
            f"  const DISPLAY_SOURCE_REVIEW_SHA256 = {json.dumps(value['source_review_sha256'])};\n"
            f"  const DISPLAY_READINGS = {json.dumps(readings, ensure_ascii=False, indent=2)};\n"
            "  // END GENERATED DISPLAY READINGS")


@lru_cache(maxsize=2)
def check_browser(repository):
    text = (Path(repository) / BROWSER_PATH).read_text(encoding="utf-8")
    require(browser_section(repository) in text, "browser readings differ from the authority")


def readings(row, source, body):
    """Both reading texts of one prayer, refused unless every reviewed hash holds."""
    sha, part = endings.sha, source["languages"]["en"]
    require(source["source_id"] == row["source_id"] and source["method_id"] == endings.METHOD_ID, "different source")
    require(sha(source) == row["public_descriptor_sha256"]
            and source["translation_binding_sha256"] == row["translation_binding_sha256"], "source descriptor differs")
    require(sha(body) == part["body_sha256"] == row["source_body_sha256"] and part["cue_start"] == row["cue_start"], "source body differs")
    raw, edit = body.encode("utf-16-le"), row["operation"]
    prefix = raw[:row["cue_start"] * 2].decode("utf-16-le")
    require(edit["offset_unit"] == "utf16" and edit["strictly_before_original_cue"] is True
            and 0 <= edit["start"] <= edit["end"] < row["cue_start"], "edit leaves the petition")
    require(sha(prefix) == edit["source_prefix_sha256"]
            and raw[edit["start"] * 2:edit["end"] * 2].decode("utf-16-le") == edit["old"], "edit preimage differs")
    result = {}
    for role, variant in row["variants"].items():
        priest = prefix + (part["full_conclusion"] if role == "conclusion-provider" else "")
        text = priest.encode("utf-16-le")
        display = text[:edit["start"] * 2].decode("utf-16-le") + edit["new"] + text[edit["end"] * 2:].decode("utf-16-le")
        require(sha(priest) == variant["priest_text_sha256"] and sha(display) == variant["display_text_sha256"], "reading text differs")
        result[role] = display
    require(set(result) == {"conclusion-provider", "petition"}, "reviewed roles differ")
    return result


def check_public(repository, source, body):
    """Release gate for one published descriptor and its English body."""
    row = authority(repository)[1].get(tuple(source["target"]))
    if row is not None:
        check_browser(repository)
        readings(row, source, body)
