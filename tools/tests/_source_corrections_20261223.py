"""The 1962 proper rows as they stood before the text corrections of 2026-12-23.

Older regressions freeze whole inventory rows by hash. They keep their meaning
by reading each corrected row as it was, and only if the corrected row is the
recorded one: any other change to it still fails.
"""
import copy
import hashlib
import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent / "fixtures/missal-source-corrections-20261223.json"
_DATA = json.loads(FIXTURE.read_text(encoding="utf-8"))


def _digest(row: dict) -> str:
    return hashlib.sha256(json.dumps(
        row, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _key(row: dict) -> tuple:
    return (row["mass"], row.get("form_id", "main"), row["proper"], row.get("cycle", "all"), row.get("occurrence", 1))


def _prior(kind: str, row: dict) -> dict:
    for one in _DATA[kind]:
        if tuple(one["key"]) == _key(row) and one["before"].get("form") == row.get("form"):
            if _digest(row) != one["after_sha256"]:
                raise AssertionError(f"corrected row is not the recorded one: {one['key']}")
            return copy.deepcopy(one["before"])
    return row


def prior_english(row: dict) -> dict:
    return _prior("english", row)


def prior_latin(row: dict) -> dict:
    return _prior("latin", row)
