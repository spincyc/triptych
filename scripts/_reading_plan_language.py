"""Translate reading-plan prose without translating the passage identities."""
from __future__ import annotations

import csv
from pathlib import Path

from _bible_artifacts import select_book_index
from _bible_editions import EDITIONS


def _read(path: Path) -> dict:
    import yaml

    class Loader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            result = super().construct_mapping(node, deep)
            if len(result) != len(node.value):
                raise ValueError(f"{path}: duplicate key at {node.start_mark}")
            return result

    try:
        document = yaml.load(path.read_text(encoding="utf-8"), Loader=Loader)
    except (OSError, yaml.YAMLError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    if not isinstance(document, dict):
        raise ValueError(f"{path}: top level must be a mapping")
    return document


def _check_translation(path: Path, plan: dict, text: dict) -> None:
    """Require exactly the source's prose fields, including optional notes."""
    def check(record, fields, where, *, prose=True):
        if not isinstance(record, dict) or set(record) != set(fields):
            raise ValueError(f"{path}: {where} keys do not match the plan")
        if prose:
            for key, value in record.items():
                if not isinstance(value, str) or not value.strip():
                    raise ValueError(f"{path}: {where} {key} needs text")

    check(text, ("title", "omissions", "precedents", "tiers", "periods", "readings"), "translation", prose=False)
    for key in ("title", "omissions", "precedents"):
        check({key: text[key]}, [key], "plan")
    check(text["tiers"], plan["tiers"], "tiers", prose=False)
    for key, tier in text["tiers"].items():
        check(tier, ("label", "description"), f"tier {key}")
    periods = plan["periods"]
    check(text["periods"], (p["key"] for p in periods), "periods", prose=False)
    for key, period in text["periods"].items():
        check(period, ("label", "summary"), f"period {key}")
    readings = [r for p in periods for r in p["readings"]]
    check(text["readings"], (r["order"] for r in readings), "readings", prose=False)
    if any(type(order) is not int for order in text["readings"]):
        raise ValueError(f"{path}: reading keys must be integer orders")
    for r in readings:
        fields = ("title", "note") if r.get("note") else ("title",)
        check(text["readings"][r["order"]], fields, f"reading {r['order']}")


def load_plan(path: Path) -> dict:
    plan = _read(path)
    if "translations" not in plan:
        return plan
    if plan["translations"] != ["es-US"]:
        raise ValueError(f"{path}: unsupported plan translations")
    translation = path.parent / "es-US" / path.name
    text = _read(translation)
    _check_translation(translation, plan, text)
    artifacts = path.parent.parent / "works" / EDITIONS["torres-amat"]["artifacts"]
    index = select_book_index(artifacts.parent)
    if index is None:
        raise ValueError(f"{path}: missing Torres Amat book index")
    with index.open(encoding="utf-8", newline="") as handle:
        books = {r["modern_name"]: r["edition_title"] for r in csv.DictReader(handle, delimiter="\t")}
    used = {r["book"] for p in plan["periods"] for r in p["readings"]}
    for book in used:
        if not books.get(book):
            raise ValueError(f"{path}: no Spanish book name for {book!r}")
    text["books"] = {book: books[book] for book in sorted(used)}
    plan["translations"] = {"es-US": text}
    return plan


def localized_plan(document: dict, language: str) -> dict:
    if language == "en-US":
        return document
    text = document.get("translations", {}).get(language)
    if not text:
        raise ValueError(f"no reading plan translation for {language}")
    return {
        **document,
        **{key: text[key] for key in ("title", "omissions", "precedents")},
        "tiers": {key: {**tier, **text["tiers"][key]} for key, tier in document["tiers"].items()},
        "periods": [
            {**period, **text["periods"][period["key"]], "readings": [
                {**reading, **text["readings"][reading["order"]], "book_label": text["books"][reading["book"]]}
                for reading in period["readings"]
            ]}
            for period in document["periods"]
        ],
    }
