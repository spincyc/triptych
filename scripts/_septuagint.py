"""Edition-native Septuagint holdings and reviewed links to the local canon."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import tomllib
from urllib.parse import quote
from collections import defaultdict
from functools import cached_property, lru_cache
from pathlib import Path

import yaml

from _bible_artifacts import READABLE_RIGHTS
from _canon import books as canon_books
from _catena import fragment_extents, load_edges
from _safe_files import read_file

ROOT = Path(__file__).resolve().parents[1]
SOURCES = Path("src/sources")
CROSSWALK = SOURCES / "inventories/septuagint-crosswalk-v1.toml"
NATIVE_FRAGMENTS = SOURCES / "commentary/septuagint-native-fragments.yaml"
WITNESSES = SOURCES / "commentary/septuagint-book-witnesses.yaml"
GREEK = SOURCES / "works/swete/old-testament-in-greek/editions/first1kgreek-tei-ed91552c"
BRENTON = SOURCES / "works/lancelot-brenton/septuagint-english-translation/editions/ebible-eng-brenton"
CLEMENTINE = SOURCES / "bibles/clementine-vulgate/chapters"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_index(items, key):
    result = {}
    for item in items:
        value = item[key]
        require(value not in result, f"duplicate {key}: {value}")
        result[value] = item
    return result


class Tables:
    """Read only manifest-owned, rights-cleared, digest-verified files from one edition."""

    def __init__(self, root, edition, edition_id, *, index=None):
        self.root = root
        self.id = edition_id
        self.read = index.read if index is not None else lambda path: read_file(root, path)
        self.paths = {}
        manifests = []
        directory = edition / "artifacts"
        paths = (index.paths(str(directory) + "/", "/artifact.toml") if index is not None else
                 (str(path.relative_to(root)) for path in (root / directory).glob("*/artifact.toml")))
        for relative in sorted(paths):
            path = root / relative
            manifest = tomllib.loads(self.read(relative).decode())
            require(manifest["edition_id"] == edition_id, f"wrong edition at {path}")
            manifests.append(manifest)
            self.paths[manifest["id"]] = path.parent.relative_to(root)
        self.artifacts = unique_index(manifests, "id")
        index = [item for item in manifests if Path(item.get("path", "")).name == "book-index.tsv"]
        require(len(index) == 1, f"{edition_id}: expected one native book index")
        self.index = self.rows(index[0]["id"])

    def data(self, identifier, *, editorial_source=False):
        item = self.artifacts[identifier]
        require(
            item["storage"] == "tracked"
            and item["rights_status"] in READABLE_RIGHTS
            and (editorial_source or item.get("indexable")),
            f"{identifier}: source is not readable",
        )
        path = Path(item["path"])
        require(path.parent == self.paths[identifier], f"{identifier}: payload outside owning directory")
        data = self.read(str(path))
        require(
            len(data) == item["byte_size"] and hashlib.sha256(data).hexdigest() == item["sha256"],
            f"{identifier}: source bytes differ from manifest",
        )
        return data

    @lru_cache(maxsize=128)
    def rows(self, identifier):
        return list(csv.DictReader(io.StringIO(self.data(identifier).decode()), delimiter="\t"))


class NativeFragments:
    """The Greek witness and commentaries linked to its native addresses."""

    def __init__(self, root, greek_id, *, index=None):
        self.root = root
        self.read = index.read if index is not None else lambda path: read_file(root, path)
        self.greek = Tables(root, GREEK, greek_id, index=index)
        self.greek_index = unique_index(self.greek.index, "member")

    @cached_property
    def native_fragment_rows(self):
        register = yaml.safe_load(self.read(str(NATIVE_FRAGMENTS)))
        require(register["schema"] == 1, "unknown native fragment schema")
        require(register["greek_edition_id"] == self.greek.id, "native fragments belong to a different edition")
        by_member = defaultdict(list)
        seen = set()
        for row in register["fragments"]:
            key = row["member"]
            witness = self.greek_index.get(key)
            require(witness and witness["artifact_id"] == row["artifact_id"], f"{key}: wrong native row artifact")
            require(row["evidence"] in {"running-text", "apparatus", "running-text-and-apparatus"},
                    f"{key}: unknown witness layer")
            require(row["basis"].strip() and row["print_url"].startswith("https://") and row["print_page"] > 0,
                    f"{key}: missing edition evidence")
            ordinal = row["ordinal"]
            rows = self.greek.rows(row["artifact_id"])
            require(type(ordinal) is int and 1 <= ordinal <= len(rows), f"{key}: unknown native row {ordinal}")
            actual = rows[ordinal - 1]
            require((actual["ordinal"], actual["chapter"], actual["verse"]) ==
                    (str(ordinal), row["chapter"], row["verse"]), f"{key}: stale native fragment address {ordinal}")
            identity = (key, ordinal, row["passage_id"])
            require(identity not in seen, f"{key}: duplicate native fragment {identity}")
            seen.add(identity)
            by_member[key].append(row)
        return by_member

    @lru_cache(maxsize=512)
    def native_source_passage(self, record_path, passage_id, digest):
        path = Path(record_path)
        require(path.is_relative_to(SOURCES / "works") and path.parent.name == "passages" and
                path.parent.parent.parent.name == "editions" and path.suffix == ".toml",
                f"{passage_id}: expected a source-library passage manifest")
        data = self.read(record_path)
        require(hashlib.sha256(data).hexdigest() == digest, f"{passage_id}: stale native passage review")
        passage = tomllib.loads(data.decode())
        edition_dir = path.parent.parent
        edition = tomllib.loads(self.read(str(edition_dir / "edition.toml")).decode())
        work = tomllib.loads(self.read(str(edition_dir.parent.parent / "work.toml")).decode())
        require(passage["record_type"] == "passage" and passage["id"] == passage_id and
                passage["edition_id"] == edition["id"] and edition["work_id"] == work["id"] and
                {"inspected", "verified"} <= set(passage["states"]) and passage["text"].strip(),
                f"{passage_id}: unverified or foreign source passage")
        return {
            "passage_id": passage_id,
            "work_id": work["id"],
            "edition_id": edition["id"],
            "title": work["title"],
            "author": work["responsible"],
            "locus": passage["locus"],
            "source_extent": {k: passage[k] for k in ("artifact_id", "artifact_sha256", "segment_id",
                                                       "physical_line_ranges") if k in passage},
            "passage_sha256": digest,
            "source_reader": "sources/#passage=" + quote(passage_id, safe=""),
        }

    def native_fragments(self, key, chapter=None, verse=None, ordinal=None):
        matches = []
        for row in self.native_fragment_rows.get(key, ()):
            if ((chapter is not None and chapter != row["chapter"]) or
                    (verse is not None and verse != row["verse"]) or
                    (ordinal is not None and ordinal != row["ordinal"])):
                continue
            passage = self.native_source_passage(row["passage_path"], row["passage_id"], row["passage_sha256"])
            address = {field: row[field] for field in
                       ("member", "chapter", "verse", "ordinal", "artifact_id", "evidence",
                        "print_page", "print_url", "basis")}
            matches.append({
                **address, **passage, "greek_edition_id": self.greek.id,
                "greek_artifact_sha256": self.greek.artifacts[row["artifact_id"]]["sha256"],
                "native_reader": "sources/#edition=" + quote(self.greek.id, safe="") + "&native=" +
                                 quote(f"{key}/{row['ordinal']}", safe=""),
            })
        return matches

    def native_reviews_by_passage(self):
        """Pin the source extent and each distinct piece of edition-native evidence."""
        by_passage = {}
        for member in sorted(self.native_fragment_rows):
            for link in self.native_fragments(member):
                pid = link["passage_id"]
                record = by_passage.setdefault(pid, {
                    "kind": "septuagint-native", "work_id": link["work_id"], "edition_id": link["edition_id"],
                    "passage_id": pid, "passage_sha256": link["passage_sha256"], "locus": link["locus"],
                    "source_extent": link["source_extent"], "addresses": [],
                })
                require(record["passage_sha256"] == link["passage_sha256"],
                        f"{pid}: inconsistent source passage in native reviews")
                record["addresses"].append({k: link[k] for k in (
                    "greek_edition_id", "member", "chapter", "verse", "ordinal", "artifact_id",
                    "greek_artifact_sha256", "evidence", "print_page", "print_url", "basis")})
        for record in by_passage.values():
            record["addresses"].sort(key=lambda a: (a["member"], a["ordinal"]))
        return by_passage

    def browser_product(self):
        rows = {}
        for member in self.native_fragment_rows:
            for entry in self.native_fragments(member):
                ordinal = entry["ordinal"]
                key = f"{member}/{ordinal}"
                artifact = self.greek.artifacts[entry["artifact_id"]]
                row = rows.setdefault(key, {
                    "member": member, "title": self.greek_index[member]["title"], "ordinal": ordinal,
                    "chapter": entry["chapter"], "verse": entry["verse"],
                    "text": self.greek.rows(artifact["id"])[ordinal - 1]["text"],
                    "rights_basis": artifact["rights_basis"], "commentary": [],
                })
                row["commentary"].append({k: entry[k] for k in (
                    "passage_id", "author", "title", "locus", "evidence", "print_page", "print_url", "basis")})
        return {"greek_edition_id": self.greek.id, "rows": rows}


def native_browser_product(root, *, index=None):
    read = index.read if index is not None else lambda path: read_file(root, path)
    greek_id = tomllib.loads(read(str(CROSSWALK)).decode())["greek_edition_id"]
    return NativeFragments(root, greek_id, index=index).browser_product()


class Catalogue(NativeFragments):
    def __init__(self, root):
        self.root = root
        self.map = tomllib.loads(read_file(root, str(CROSSWALK)).decode())
        require(self.map["schema"] == "triptych-septuagint-crosswalk/v1", "unknown crosswalk schema")
        self.native = unique_index(self.map["books"], "member")
        self.all_books = canon_books(root)
        self.canon = {x["token"]: x for x in self.all_books if x["testament"] == "old"}
        super().__init__(root, self.map["greek_edition_id"])
        self.brenton = Tables(root, BRENTON, self.map["brenton_edition_id"])
        self.english_index = unique_index(self.brenton.index, "token")
        self.english_files = {
            Path(v["path"]).name: k
            for k, v in self.brenton.artifacts.items()
            if v["id"].rsplit(".", 1)[-1].startswith("verse-text-")
        }

    @cached_property
    def witnesses(self):
        return yaml.load(
            read_file(self.root, str(WITNESSES)), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        )

    @cached_property
    def harvest(self):
        path = self.witnesses["harvest_register"]
        audit = yaml.load(read_file(self.root, path), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        return unique_index(audit["books"], "token")

    @cached_property
    def fragments(self):
        by_book = defaultdict(list)
        for row in load_edges(self.root)["fragments"]:
            for extent in fragment_extents(row):
                by_book[extent.token].append((row["passage_id"], extent))
        return by_book

    def fragment_ids(self, token, chapter=None, verse=None):
        return sorted(
            {
                pid
                for pid, ext in self.fragments[token]
                if chapter is None
                or (
                    ext.touches(int(chapter))
                    and (verse is None or ext.start <= (int(chapter), int(verse)) <= ext.end)
                )
            }
        )

    def leads(self, group, key):
        entries = self.witnesses[group].get(key, {}).get("witnesses", [])
        return [{**self.witnesses["witnesses"][e["id"]], **e} for e in entries]

    def coverage(self):
        rows = [
            {
                "token": r["token"],
                "name": r["name"],
                "testament": r["testament"],
                "held_fragments": len(self.fragment_ids(r["token"])),
            }
            for r in self.all_books
        ]
        distinct = {pid for entries in self.fragments.values() for pid, _ in entries}
        return {
            "fragment_coverage": rows,
            "distinct_fragments": len(distinct),
            "books_with_fragments": sum(bool(r["held_fragments"]) for r in rows),
        }

    def native_key(self, term):
        term = term.removeprefix("urn:cts:greekLit:")
        if term in self.native:
            return term
        matches = [
            k
            for k, v in self.native.items()
            if term.casefold()
            in {
                v["title"].casefold(),
                v["title"].partition(" (")[0].casefold(),
                self.greek_index[k]["title"].casefold(),
            }
        ]
        if len(matches) > 1:
            raise ValueError(f"ambiguous Greek title {term}: {', '.join(matches)}")
        if not matches:
            raise KeyError(f"unknown Swete member or title: {term}")
        return matches[0]

    def book_key(self, side, term):
        if side == "native":
            return self.native_key(term)
        index = self.canon if side == "canonical" else self.english_index
        if term in index:
            return term
        fields = ("name", "title") if side == "canonical" else ("edition_title", "modern_name", "douay_title")
        matches = [
            k
            for k, v in index.items()
            if term.casefold() in {x.casefold() for x in (k, *(v[f] for f in fields)) if x}
        ]
        if len(matches) > 1:
            raise ValueError(f"ambiguous {side} book {term}: {', '.join(matches)}")
        if not matches:
            raise KeyError(f"unknown {side} book: {term}")
        return matches[0]

    def book(self, key):
        idx = self.greek_index[key]
        return {
            **self.native[key],
            "native_title": idx["title"],
            "urn": idx["urn"],
            "artifact_id": idx["artifact_id"],
            "source_artifact_id": idx["source_artifact_id"],
            "source_url": idx["source_url"],
            "rows": int(idx["rows"]),
            "chapters": int(idx["chapters"]),
        }

    @lru_cache(maxsize=128)
    def address_index(self, side, key):
        if side == "native":
            rows = self.greek.rows(self.greek_index[key]["artifact_id"])
        else:
            rows = self.brenton.rows(self.english_files[self.english_index[key]["file"]])
        chapters = defaultdict(list)
        addresses = defaultdict(list)
        for row in rows:
            chapters[row["chapter"]].append(row)
            addresses[row["chapter"], row["verse"]].append(row)
        return chapters, addresses

    @lru_cache(maxsize=2048)
    def canonical_chapter(self, key, chapter):
        if key not in self.canon or not chapter.isascii() or not chapter.isdecimal():
            raise KeyError(f"unknown Clementine chapter: {key} {chapter}")
        path = CLEMENTINE / key / f"{chapter}.json"
        if not (self.root / path).is_file():
            raise KeyError(f"unknown Clementine chapter: {key} {chapter}")
        return json.loads(read_file(self.root, str(path)))["verses"]

    def passage(self, side, key, chapter, verse=None):
        if side == "canonical":
            verses = self.canonical_chapter(key, chapter)
            rows = [
                {"chapter": chapter, "verse": v, "text": text}
                for v, text in verses.items()
                if verse is None or v == verse
            ]
        else:
            chapters, addresses = self.address_index(side, key)
            rows = (chapters.get(chapter) if verse is None else addresses.get((chapter, verse))) or []
        if not rows:
            raise KeyError(f"unknown {side} address: {key} {chapter!r} {verse!r}")
        return rows

    @cached_property
    def exact(self):
        # A citation can have multiple Greek witnesses. Keep each qualified link.
        links = defaultdict(list)
        for rule in self.map.get("ranges", []):
            require(
                rule["member"] in self.members("canonical", rule["token"]), f"unrelated Greek member: {rule}"
            )
            c, a, b = rule["canonical"]
            x, y = rule["native"]
            require(0 < a <= b and b - a == y - x and bool(rule["basis"]), f"bad range: {rule}")
            eng = rule.get("brenton")
            if eng:
                require(
                    rule["member"] in self.members("brenton", eng[0]) and eng[3] - eng[2] == b - a,
                    f"unequal Brenton range: {rule}",
                )
            for delta in range(b - a + 1):
                points = {
                    "canonical": (rule["token"], str(c), str(a + delta)),
                    "native": (rule["member"], rule["native_chapter"], str(x + delta)),
                }
                if eng:
                    points["brenton"] = (eng[0], str(eng[1]), str(eng[2] + delta))
                link = {"points": points, "basis": rule["basis"]}
                for side, point in points.items():
                    links[(side, *point)].append(link)
        return links

    def chapter_links(self, side, key, chapter):
        if side == "brenton" or not chapter.isdecimal():
            return []
        output = []
        for rule in self.map.get("chapters", []):
            token, member = rule["token"], rule["member"]
            if key != (token if side == "canonical" else member):
                continue
            first, last = rule[side]
            if not first <= int(chapter) <= last:
                continue
            dest = "native" if side == "canonical" else "canonical"
            output.append(
                {
                    "side": dest,
                    "key": member if dest == "native" else token,
                    "chapter": str(rule[dest][0] + int(chapter) - first),
                    "basis": rule["basis"],
                }
            )
        return output

    def members(self, side, key):
        if side == "native":
            return [key]
        field = "tokens" if side == "canonical" else "brenton_tokens"
        return list(
            dict.fromkeys(
                row["member"] for row in self.map["books"] + self.map.get("parts", []) if key in row[field]
            )
        )

    def lookup(self, side, key, chapter, verse, ordinal):
        key = self.book_key(side, key)
        members = self.members(side, key)
        parts = [
            p
            for p in self.map.get("parts", [])
            if p["member"] in members
            and (side == "native" or key in p["tokens" if side == "canonical" else "brenton_tokens"])
        ]
        if ordinal is not None:
            require(
                side == "native" and chapter is None and verse is None,
                "--ordinal takes a native member alone",
            )
            native_rows = self.greek.rows(self.greek_index[key]["artifact_id"])
            if not 1 <= ordinal <= len(native_rows):
                raise KeyError(f"unknown ordinal {ordinal} for {key}")
            rows = [native_rows[ordinal - 1]]
            chapter, verse = rows[0]["chapter"], rows[0]["verse"]
        else:
            require(
                verse is None or chapter is not None,
                "--verse requires --chapter (use '' for a chapterless member)",
            )
            rows = self.passage(side, key, chapter, verse) if chapter is not None else []
        if side == "native" and chapter is not None:
            parts = [p for p in parts if p["native_chapter"] == chapter]
        result = {
            "side": side,
            "key": key,
            "edition": self.map[
                {
                    "native": "greek_edition_id",
                    "canonical": "canonical_edition_id",
                    "brenton": "brenton_edition_id",
                }[side]
            ],
            "members": [self.book(k) for k in members],
            "parts": parts,
            "chapter": chapter,
            "verse": verse,
            "rows": rows,
            "verse_links": [],
            "chapter_links": [],
            "canonical_commentary": {},
            "native_commentary": {},
            "native_fragments": self.native_fragments(key, chapter, verse, ordinal) if side == "native" else [],
        }
        if chapter is not None:
            result["chapter_links"] = self.chapter_links(side, key, chapter)
        for link in self.exact.get((side, key, chapter, verse), []):
            points = {
                s: {"key": k, "chapter": ch, "verse": v, "rows": self.passage(s, k, ch, v)}
                for s, (k, ch, v) in link["points"].items()
            }
            result["verse_links"].append({"points": points, "basis": link["basis"]})
        if side == "canonical":
            locations = [(key, chapter, verse)]
        elif verse is not None:
            locations = [
                link["points"]["canonical"] for link in self.exact.get((side, key, chapter, verse), [])
            ]
        elif chapter is not None:
            locations = [
                (r["key"], r["chapter"], None) for r in result["chapter_links"] if r["side"] == "canonical"
            ]
        elif side == "brenton":
            locations = []
            for member in members:
                row = self.native[member]
                tokens = row.get("brenton_canonical_scope", {}).get(key, row["tokens"])
                locations.extend((token, None, None) for token in tokens)
        else:
            locations = [(t, None, None) for k in members for t in self.native[k]["tokens"]]
        for t, ch, v in dict.fromkeys(locations):
            ids = self.fragment_ids(t, ch, v)
            result["canonical_commentary"][t] = {
                "chapter": ch,
                "verse": v,
                "held_fragments": len(ids),
                "passage_ids": ids,
                "book_witnesses": self.leads("books", t),
                "book_harvest": {
                    "register": self.witnesses["harvest_register"],
                    "distinct_works": self.harvest[t]["distinct_works"],
                    "corroborated": self.harvest[t]["corroborated"],
                },
            }
        if side == "brenton":
            result["artifact_id"] = self.english_files[self.english_index[key]["file"]]
        if side == "native":
            result["artifact_id"] = self.greek_index[key]["artifact_id"]
        linked = {
            (p["points"]["native"]["key"], p["points"]["native"]["chapter"]) for p in result["verse_links"]
        }
        for k in members:
            if side != "native" and verse is not None and not any(m == k for m, _ in linked):
                continue
            leads = self.leads("native_extras", k)
            if side == "native" and chapter is not None:
                leads = [w for w in leads if w.get("native_chapter", chapter) == chapter]
            elif side != "native":
                scopes = (
                    {ch for m, ch in linked if m == k}
                    if verse is not None
                    else {p["native_chapter"] for p in parts if p["member"] == k}
                )
                leads = [w for w in leads if "native_chapter" not in w or w["native_chapter"] in scopes]
            if leads:
                result["native_commentary"][k] = leads
        return result

    def notes_artifact(self, key):
        parent = self.greek_index[key]["source_artifact_id"]
        choices = [
            a["id"]
            for a in self.greek.artifacts.values()
            if a.get("derived_from") == parent and Path(a["path"]).name == "enoch-page-notes.tsv"
        ]
        if len(choices) != 1:
            raise KeyError(f"no indexed page notes for {key}")
        return choices[0]

    def notes(self, term, page):
        key = self.native_key(term)
        ident = self.notes_artifact(key)
        rows = [r for r in self.greek.rows(ident) if page == "all" or r["preceding_tei_page_marker"] == page]
        if not rows:
            raise KeyError(f"no notes at TEI page marker {page}")
        return {"member": key, "title": self.native[key]["title"], "artifact_id": ident, "page_notes": rows}

    def overview(self):
        return {
            "books": [self.book(k) for k in self.native],
            "canonical_books": [
                {
                    "token": t,
                    "name": entry["name"],
                    "held_fragments": len(self.fragment_ids(t)),
                    "book_witnesses": len(self.leads("books", t)),
                }
                for t, entry in self.canon.items()
            ],
            "brenton_books": len(self.english_index),
            "greek_rows": sum(int(r["rows"]) for r in self.greek.index),
            "brenton_rows": sum(int(r["verses"]) for r in self.brenton.index),
        }

    def markdown(self):
        """The browsable book index. Links are relative to its home in docs/."""
        counts = self.coverage()
        exact_count = sum(k[0] == "canonical" for k in self.exact)
        lines = [
            "# Septuagint book index and Catena coverage",
            "",
            f"The Greek edition contains {len(self.native)} texts and the English edition contains "
            f"{len(self.english_index)} books. The cross-index identifies all {len(self.canon)} Catholic "
            f"Old Testament books and records checked verse correspondences for {exact_count} "
            "distinct Clementine verses. Greek texts include recensions and appendix works.",
            "",
            f"The Catena holds **{counts['distinct_fragments']:,} distinct fragments** across "
            f"**{counts['books_with_fragments']} of {len(self.all_books)} biblical books**. A fragment "
            "counts once in each book its reviewed Scripture extents reach. Zero means that the "
            "Catena has yet to admit a fragment for that book. The witness links lead to inspected "
            "texts or edition records. Each witness’s locator, scope and rights appear in the "
            "[commentary register](../src/sources/commentary/septuagint-book-witnesses.yaml).",
            "",
            "[Old Testament](#old-testament) · [Swete Greek texts](#swete-greek-texts) · "
            "[New Testament](#new-testament) · [Lookup examples](bibles.md#find-a-septuagint-book-or-passage)",
            "",
            "## Old Testament",
            "",
            "| Book | Held Catena fragments | Swete Greek text | Commentary sources |",
            "| --- | ---: | --- | --- |",
        ]

        def link(text, target):
            return f"[{text.replace('|', '&#124;')}]({target})"

        numbered = {key: n for n, key in enumerate(self.native, 1)}
        for t, item in self.canon.items():
            named = []
            for k in self.members("canonical", t):
                label = self.native[k]["title"]
                if t not in self.native[k]["tokens"]:
                    label += " (constituent)"
                named.append(link(label, f"#swete-{numbered[k]}"))
            leads = [link(x["author"], x["url"]) for x in self.leads("books", t)]
            lines.append(
                f'| <a id="book-{t}"></a>{item["name"]} (`{t}`) | {len(self.fragment_ids(t)):,} '
                f"| {', '.join(named)} | {', '.join(leads)} |"
            )
        lines.extend(
            [
                "",
                "## Swete Greek texts",
                "",
                "The Greek links open native rows or the exact upstream TEI. Rows include headings, "
                "lettered units and empty markers. The English column opens the related Brenton text. "
                "A book or constituent link describes scope. The "
                "[crosswalk](../src/sources/inventories/septuagint-crosswalk-v1.toml) gives the "
                "evidence for individual chapter and verse correspondences. Odes 11–13 also preserve the New Testament "
                "canticles of Mary, Simeon and Zechariah.",
                "",
                "| Greek member | Volume | Rows | Clementine Old Testament book or constituent | Brenton book or constituent |",
                "| --- | ---: | ---: | --- | --- |",
            ]
        )
        for k, rule in self.native.items():
            item = self.greek_index[k]
            source = self.greek.artifacts[item["artifact_id"]]["path"]
            parts = [p for p in self.map.get("parts", []) if p["member"] == k]
            canonical = list(dict.fromkeys(t for row in [rule, *parts] for t in row["tokens"]))
            brenton = list(dict.fromkeys(t for row in [rule, *parts] for t in row["brenton_tokens"]))
            c = [link(self.canon[t]["name"], f"#book-{t}") for t in canonical]
            b = []
            for t in brenton:
                eng = self.english_index[t]
                path = self.brenton.artifacts[self.english_files[eng["file"]]]["path"]
                b.append(link(eng["edition_title"], "../" + path))
            name = link(rule["title"], "../" + source)
            tei = link("TEI", item["source_url"])
            lines.append(
                f'| <a id="swete-{numbered[k]}"></a>{name} · {tei} | {item["volume"]} | '
                f"{int(item['rows']):,} | {', '.join(c) or '—'} | {', '.join(b) or '—'} |"
            )
        lines.extend(
            [
                "",
                "### Reception of Greek texts and constituents",
                "",
                "The locators identify the passage a witness cites or discusses.",
                "",
            ]
        )
        for k, record in self.witnesses["native_extras"].items():
            leads = self.leads("native_extras", k)
            links = [link(w["author"] + " (" + w["locator"] + ")", w["url"]) for w in leads]
            title = link(self.native[k]["title"], f"#swete-{numbered[k]}")
            lines.append(f"- {title} — " + (", ".join(links) if links else record["review_note"]))
        lines.extend(["", "## New Testament", "", "| Book | Held Catena fragments |", "| --- | ---: |"])
        for r in counts["fragment_coverage"]:
            if r["testament"] == "new":
                lines.append(f"| {r['name']} (`{r['token']}`) | {r['held_fragments']:,} |")
        lines.extend(
            [
                "",
                "Regenerate this index with "
                "`tools/tpt index-bible septuagint --format markdown > docs/septuagint-index.md`.",
                "",
            ]
        )
        return "\n".join(lines)

    def check(self):
        require(set(self.native) == set(self.greek_index), "Greek inventory and crosswalk differ")
        require(self.witnesses["schema"] == 1, "unknown witness registry schema")
        require(set(self.canon) == set(self.witnesses["books"]), "canonical commentary coverage differs")
        require(set(self.witnesses["native_extras"]) <= set(self.native), "unknown native commentary member")
        for group in ("books", "native_extras"):
            for key, record in self.witnesses[group].items():
                for lead in self.leads(group, key):
                    require(
                        all(lead.get(f) for f in ("title", "edition", "rights", "locator", "url", "evidence"))
                        and lead["status"]
                        in {"text-inspected", "edition-contents-inspected", "catalogue-only"},
                        f"{key}: incomplete commentary witness",
                    )
                if group == "books" and "held_example" in record:
                    require(record["held_example"] in self.fragment_ids(key), f"{key}: missing held example")
        parts = set()
        for r in self.map["books"] + self.map.get("parts", []):
            k = r["member"]
            require(
                k in self.native
                and set(r["tokens"]) <= set(self.canon)
                and set(r["brenton_tokens"]) <= set(self.english_index),
                f"unknown book in {r}",
            )
            for english, tokens in r.get("brenton_canonical_scope", {}).items():
                require(
                    english in r["brenton_tokens"] and set(tokens) <= set(r["tokens"]),
                    f"invalid canonical scope for {english} in {k}",
                )
            if "native_chapter" in r:
                require((k, r["native_chapter"]) not in parts, f"duplicate part in {r}")
                parts.add((k, r["native_chapter"]))
                self.passage("native", k, r["native_chapter"])
        for t in self.canon:
            require(
                self.members("canonical", t) and self.leads("books", t), f"{t}: missing book link or witness"
            )
        for t, item in self.english_index.items():
            require(self.members("brenton", t), f"{t}: no Greek member or constituent relation")
            ch, _ = self.address_index("brenton", t)
            require(sum(map(len, ch.values())) == int(item["verses"]), f"{t}: incorrect English row count")
        for k in self.witnesses["native_extras"]:
            for lead in self.leads("native_extras", k):
                if "native_chapter" in lead:
                    self.passage("native", k, lead["native_chapter"])
        for k, item in self.greek_index.items():
            ident, raw = item["artifact_id"], item["source_artifact_id"]
            parent = self.greek.artifacts[raw]
            require(
                parent["sha256"] == item["source_sha256"]
                and raw == self.greek.artifacts[ident]["derived_from"],
                f"{k}: incorrect TEI attribution",
            )
            from _swete_tei import reader_tsv

            require(
                reader_tsv(self.greek.data(raw, editorial_source=True)) == self.greek.data(ident),
                f"{k}: TEI extraction differs",
            )
            rows = self.greek.rows(ident)
            require(
                len(rows) == int(item["rows"]) and all(r["ordinal"] == str(i) for i, r in enumerate(rows, 1)),
                f"{k}: incorrect native ordinals",
            )
        for r in self.map.get("chapters", []):
            start, end = r["canonical"]
            first, last = r["native"]
            require(start <= end and end - start == last - first and r["basis"], f"invalid chapter rule {r}")
            for delta in range(end - start + 1):
                self.passage("canonical", r["token"], str(start + delta))
                self.passage("native", r["member"], str(first + delta))
        from _swete_tei import enoch_notes_tsv

        enoch = self.notes_artifact("tlg1463.tlg001.1st1K-grc1")
        raw = self.greek.artifacts[enoch]["derived_from"]
        require(
            enoch_notes_tsv(self.greek.data(raw, editorial_source=True)) == self.greek.data(enoch),
            "Enoch page-note extraction differs",
        )
        seen = set()
        for (side, k, ch, v), matches in self.exact.items():
            found = self.passage(side, k, ch, v)
            require(len(found) == 1 and found[0]["text"], f"ambiguous or empty {side} verse: {k} {ch}:{v}")
            if side == "native":
                require(len(matches) == 1, f"duplicate Greek verse correspondence: {k} {ch}:{v}")
                seen.add((k, ch, v))
        require(
            read_file(self.root, "docs/septuagint-index.md").decode() == self.markdown(),
            "refresh docs/septuagint-index.md with index-bible septuagint --format markdown",
        )
        native_count = sum(len(self.native_fragments(member)) for member in self.native_fragment_rows)
        return {
            "native_fragment_links": native_count,
            "greek_members": len(self.native),
            "greek_rows": sum(int(r["rows"]) for r in self.greek.index),
            "brenton_books": len(self.english_index),
            "canonical_books": len(self.canon),
            "canonical_verses_linked": sum(1 for x in self.exact if x[0] == "canonical"),
            "greek_verses_linked": len(seen),
            "reviewed_ranges": len(self.map["ranges"]),
            "canonical_books_with_fragments": sum(bool(self.fragments[t]) for t in self.canon),
        }


def run(args):
    cat = Catalogue(ROOT)
    if args.format == "markdown":
        require(
            not args.json
            and not args.check_catalogue
            and not args.coverage
            and all(
                v is None
                for v in (
                    args.canonical,
                    args.native,
                    args.brenton,
                    args.chapter,
                    args.verse,
                    args.ordinal,
                    args.notes,
                )
            ),
            "markdown output is the complete book index and takes no selectors",
        )
        return {"markdown": cat.markdown()}
    if args.notes is not None:
        require(
            args.native and args.chapter is None and args.verse is None and args.ordinal is None,
            "--notes takes a native member and optional printed page marker",
        )
        return cat.notes(args.native, args.notes)
    if args.check_catalogue or args.coverage:
        require(
            all(
                v is None
                for v in (args.canonical, args.native, args.brenton, args.chapter, args.verse, args.ordinal)
            ),
            "--check and --coverage take no book or passage selectors",
        )
        return cat.check() if args.check_catalogue else cat.coverage()
    for side in ("canonical", "native", "brenton"):
        if (term := getattr(args, side)) is not None:
            return cat.lookup(side, term, args.chapter, args.verse, args.ordinal)
    require(
        args.chapter is None and args.verse is None and args.ordinal is None,
        "choose a book with --canonical, --native or --brenton",
    )
    return cat.overview()


def render(payload):
    if "markdown" in payload:
        print(payload["markdown"], end="")
    elif "page_notes" in payload:
        print(f"{payload['title']}  {payload['member']}  /  {payload['artifact_id']}")
        for r in payload["page_notes"]:
            print(f"TEI page marker {r['preceding_tei_page_marker']}, note {r['note_ordinal']}  {r['text']}")
    elif "fragment_coverage" in payload:
        print(
            f"{payload['distinct_fragments']} distinct held fragments across {payload['books_with_fragments']} books"
        )
        print("Book | Testament | Held Catena fragments")
        for r in payload["fragment_coverage"]:
            print(f"{r['name']} ({r['token']}) | {r['testament']} | {r['held_fragments']}")
    elif "reviewed_ranges" in payload:
        for key, value in payload.items():
            print(f"{key.replace('_', ' ')}: {value}")
    elif "books" in payload:
        print(f"Swete: {len(payload['books'])} members, {payload['greek_rows']} indexed rows")
        print(f"Brenton: {payload['brenton_books']} books, {payload['brenton_rows']} indexed rows")
        for row in payload["books"]:
            print(f"{row['member']}  {row['title']}  {row['rows']} rows  [{', '.join(row['tokens'])}]")
        print("Canonical book | held Catena fragments | reviewed book witnesses")
        for row in payload["canonical_books"]:
            print(f"{row['name']} ({row['token']}) | {row['held_fragments']} | {row['book_witnesses']}")
    else:
        print(f"{payload['edition']}  {payload['key']}")
        matched = {p["points"]["native"]["key"] for p in payload["verse_links"]}
        for row in payload["members"]:
            if matched and row["member"] not in matched:
                continue
            print(f"{row['title']}  {row['member']}  {row['rows']} rows  /  {row['note']}")
        for part in payload["parts"]:
            print(f"  {part['native_chapter']}  {part['title']}  /  {part['note']}")
        for row in payload["rows"]:
            ordinal = f" [row {row['ordinal']}]" if "ordinal" in row else ""
            print(f"{row['chapter']}:{row['verse']}{ordinal}  {row['text']}")
        for link in payload["verse_links"]:
            for side, pt in link["points"].items():
                if side != payload["side"]:
                    print(f"  {side} {pt['key']} {pt['chapter']}:{pt['verse']}  {pt['rows'][0]['text']}")
            print(f"  {link['basis']}")
        if payload["verse"] is not None and not payload["verse_links"]:
            print("No reviewed verse correspondence.")
        for link in payload["chapter_links"]:
            print(
                f"  Chapter correspondence: {link['side']} {link['key']} {link['chapter']}  /  {link['basis']}"
            )
        for t, cat in payload["canonical_commentary"].items():
            address = " ".join(str(x) for x in (t, cat["chapter"], cat["verse"]) if x is not None)
            print(f"Held Catena fragments at {address}: {cat['held_fragments']}")
            if cat["verse"] is not None:
                for pid in cat["passage_ids"]:
                    print(f"  {pid}")
            print(f"Book-level commentary witnesses for {t}:")
            for w in cat["book_witnesses"]:
                print(f"  {w['author']}, {w['title']}  /  {w['locator']}  {w['url']}")
        for fragment in payload["native_fragments"]:
            layer = fragment["evidence"].replace("-", " ")
            print(f"  {fragment['author']}, {fragment['title']} {fragment['locus']}  /  "
                  f"{fragment['chapter']}:{fragment['verse']} [row {fragment['ordinal']}, {layer}]")
            print(f"  {fragment['basis']}")
            print(f"  Swete p. {fragment['print_page']} {fragment['print_url']}")
            print(f"  Read the Greek row: {fragment['native_reader']}")
            print(f"  Read the source: {fragment['source_reader']}")
        native_leads = defaultdict(list)
        for k, leads in payload["native_commentary"].items():
            for w in leads:
                label = f"{w['author']}, {w['title']}  /  {w['locator']}  {w['url']}"
                native_leads[label].append(k)
        if native_leads:
            print("Reception witnesses for the named Greek books or constituents:")
        for label, keys in native_leads.items():
            print(f"  {label}  [{', '.join(keys)}]")
    return 0
