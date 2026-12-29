"""Resume acquisition by intellectual work and by independently reviewed expression.

Book and chapter harvests describe leads. Only a declared work ID establishes
identity with a library work; a holding join can instead point at one homily
in a collection. A complete source receipt pins an entire edition expression,
and the separate unit review digest covers the admitted records and all their
edges. The normal source-library and Catena gates validate the underlying corpus.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import tomllib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

import _artifact_store
import _canon
import _catena
import _catena_audit
import _catena_notes
import _catena_scope
import _containment
import _coverage
import _septuagint


SCHEMA = "triptych-catena-acquisition-queue/v1"
BASE = Path("src/sources/commentary")
REGISTER = Path("src/sources/inventories/catena-whole-work-reviews-v1.toml")
SCRIPTURAL_TYPES = {
    "biblical-commentary", "biblical-commentary-collection", "medieval-biblical-commentary",
    "patristic-biblical-commentary", "patristic-catena", "patristic-commentary",
    "patristic-pauline-commentary", "patristic-psalm-commentary",
}
PRIORITIES = (
    "review-native-unit", "review-constituent-attributions", "enumerate-native-units",
    "inspect-registered-edition", "inspect-located-witness", "review-identity",
    "locate-complete-edition", "resolve-recorded-gap", "acquire-original",
    "locate-english-expression", "review-author-standing",
    "original-verified-english-gap", "all-requested-expressions-verified", "excluded",
)


# What a passage without a row can be, once it is reviewed, in a work read to its end. A redundant
# container is a longer cut whose words finer passages of the same edition carry.
SETTLED = ("no-scripture-commentary", "incidental-citation", "redundant-container")


def read_toml(path):
    with path.open("rb") as handle:
        return tomllib.load(handle)


def folded(value):
    return value.strip().casefold()


class Names:
    """The reviewed author/title groups; a catalog near-match stays a candidate."""

    def __init__(self, document):
        review = document["review"]
        self.authors = {folded(row["also"]): row["author"] for row in review["same_authors"]}
        self.groups = {}
        self.work_ids = {}
        self.ambiguous = {}
        for group in document["groups"]:
            canonical = (group["author"], group["work"])
            for title in [*group["titles"], group["work"]]:
                key = self.key(group["author"], title)
                if self.groups.setdefault(key, canonical) != canonical:
                    raise ValueError(f"Conflicting alias groups for {key}")
        for row in review["canonical_work_ids"]:
            self.identify(row["author"], row["work"], row["work_id"])
        for row in review["ambiguous_titles"]:
            self.ambiguous[self.key(row["author"], row["title"])] = row["reason"]

    def key(self, author, title):
        return folded(self.authors.get(folded(author), author)), folded(title)

    def identify(self, author, title, work_id):
        key = self.key(*self.display(author, title))
        if self.work_ids.setdefault(key, work_id) != work_id:
            raise ValueError(f"Conflicting canonical work IDs for {key}")

    def display(self, author, title):
        return self.groups.get(self.key(author, title), (self.authors.get(folded(author), author), title))

    def resolve(self, author, title):
        author, title = self.display(author, title)
        key = self.key(author, title)
        if key not in self.ambiguous and key in self.work_ids:
            return self.work_ids[key], author, title
        return "lead:" + "/".join(quote(part, safe="") for part in key), author, title


def distinct_strings(values, field):
    if not isinstance(values, list) or any(not isinstance(x, str) or not x.strip() for x in values):
        raise ValueError(f"{field} must contain nonempty unit labels")
    if len(values) != len(set(values)):
        raise ValueError(f"{field} repeats a unit label")
    return values


def review_digest(units, by_unit, edges, artifact_sha256):
    """Pin the evidence and assignment for each unit actually signed off."""
    payload = [[unit, [[pid, digest, edges[pid]] for pid, digest in by_unit[unit]]]
               for unit in sorted(units)]
    raw = json.dumps([artifact_sha256, payload], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def volume_assignments(root, row, library, units):
    """Check the ordered source volumes and their complete partition of the unit roster."""
    volumes = row["volumes"]
    if not isinstance(volumes, list) or len(volumes) < 2:
        raise ValueError("a multi-volume expression requires at least two volumes")
    if not all(isinstance(v, dict) and set(v) == {"artifact_id", "sha256", "units"} for v in volumes):
        raise ValueError("each source volume needs its artifact, checksum and units")
    if (volumes[0]["artifact_id"], volumes[0]["sha256"]) != (row["artifact_id"], row["sha256"]):
        raise ValueError("first volume differs from the primary expression artifact")
    assignments = {}
    seen = set()
    for volume in volumes:
        aid = volume["artifact_id"]
        if aid in seen or aid not in library["artifacts"]:
            raise ValueError(f"unknown or repeated source volume {aid}")
        seen.add(aid)
        record = read_toml(root / library["artifacts"][aid]["path"])
        checksum = volume["sha256"]
        if (record["edition_id"] != row["edition_id"] or record["sha256"] != checksum
                or not re.fullmatch("[0-9a-f]{64}", checksum)):
            raise ValueError(f"{aid}: foreign source volume or stale checksum")
        if record["storage"] == "tracked":
            with (root / record["path"]).open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != checksum:
                    raise ValueError(f"{aid}: tracked volume bytes differ")
        elif not record.get("retrieved") or not record.get("source_url"):
            raise ValueError(f"{aid}: off-tree volume has no recorded retrieval and source")
        labels = distinct_strings(volume["units"], f"{aid} units")
        if not labels or any(label in assignments for label in labels):
            raise ValueError(f"{aid}: empty or overlapping source volume")
        assignments.update(dict.fromkeys(labels, aid))
    if list(assignments) != units:
        raise ValueError("volume assignments must cover the complete unit roster in its declared order")
    return assignments


def passage_uses_volume(root, record, library, expected):
    """Follow the passage's own segment and local derivative chain to its volume."""
    if record.get("segment_id"):
        segment = read_toml(root / library["segments"][record["segment_id"]]["path"])
        artifact = segment["artifact_id"]
    else:
        artifact = record.get("artifact_id")
    seen = set()
    while artifact in library["artifacts"] and artifact not in seen:
        if artifact == expected:
            return True
        seen.add(artifact)
        parent = read_toml(root / library["artifacts"][artifact]["path"])
        if parent["edition_id"] != record["edition_id"]:
            return False
        artifact = parent.get("derived_from")
    return False


def reviewed_constituents(root, work_id, library, containers, scope):
    """Resolve named scholarly constituents against their responsible source authors."""
    matches = [entry for entry in containers if entry.get("id") == work_id]
    if len(matches) != 1 or matches[0].get("status") not in {"resolved", "partial"}:
        raise ValueError(f"{work_id}: no reviewed containment record for anthology receipt")
    container = matches[0]
    manifest = root / library["works"][work_id]["path"]
    if hashlib.sha256(manifest.read_bytes()).hexdigest() != container["manifest_sha256"]:
        raise ValueError(f"{work_id}: stale anthology containment record")
    parts = {}
    for part in container["constituents"]:
        identifier = part.get("work_id")
        if not identifier:
            continue
        source = library["works"].get(identifier, {})
        if (identifier in parts or identifier == work_id or source.get("responsible") != part["author"]
                or part["title"] not in {source.get("title"), *source.get("alternate_titles", [])}):
            raise ValueError(f"{work_id}: ambiguous or foreign scholarly constituent {identifier}")
        if scope.allowed_work(identifier):
            parts[identifier] = part
    return parts


def expression_progress(root, row, library, edges, non_exegetical, native_reviews=None, *,
                        containers=(), scope=None, attribution_holds=None, withdrawn=None):
    native_reviews = {} if native_reviews is None else native_reviews
    wid, eid, aid = (row[key] for key in ("work_id", "edition_id", "artifact_id"))
    edition = library["editions"].get(eid, {})
    if edition.get("work_id") != wid or aid not in library["artifacts"]:
        raise ValueError(f"{eid}: whole-expression receipt has an unknown or foreign record")
    manifest = read_toml(root / library["artifacts"][aid]["path"])
    digest = row["sha256"]
    if not re.fullmatch("[0-9a-f]{64}", digest) or manifest.get("sha256") != digest or not row["basis"].strip():
        raise ValueError(f"{eid}: stale artifact checksum or missing bounds")
    if row.get("segment_id"):
        segment = read_toml(root / library["segments"][row["segment_id"]]["path"])
        if (segment["edition_id"] != eid or segment["artifact_id"] != aid
                or segment["artifact_sha256"] != digest or "verified" not in segment["states"]):
            raise ValueError(f"{eid}: whole-expression segment belongs to different evidence")
    elif manifest["edition_id"] != eid:
        raise ValueError(f"{eid}: an enclosing artifact needs a verified constituent segment")
    role, english = row["role"], edition["language"] in {"en", "eng"}
    if role not in {"original", "original-english", "english-translation"} or english != (role != "original"):
        raise ValueError(f"{eid}: expression role disagrees with edition language")
    if role.startswith("original"):
        work = read_toml(root / library["works"][wid]["path"])
        codes = {"lat": "la", "eng": "en", "gre": "el"}
        languages = {codes.get(x, x) for x in work.get("languages", [])}
        language = edition["language"]
        if codes.get(language, language) not in languages:
            raise ValueError(f"{eid}: original language is not established by its work")
    delivery_state = None
    if manifest["storage"] == "tracked":
        path = root / manifest["path"]
        delivery = _artifact_store.known_external(root, manifest["path"])
        if delivery is None:
            with path.open("rb") as artifact:
                if hashlib.file_digest(artifact, "sha256").hexdigest() != digest:
                    raise ValueError(f"{eid}: tracked whole-expression bytes differ")
        else:
            if (delivery["kind"] != "source-evidence" or delivery["sha256"] != digest
                    or delivery["bytes"] != manifest["byte_size"]
                    or delivery["media_type"] != manifest["media_type"]):
                raise ValueError(f"{eid}: external whole-expression delivery differs from its artifact")
            if path.exists() or _artifact_store.cache_path(root, delivery).exists():
                _artifact_store.resolve(root, manifest["path"], fetch=False)
                delivery_state = "local-bytes-verified"
            else:
                delivery_state = "declared-unhydrated"
    elif not manifest.get("retrieved") or not manifest.get("source_url"):
        raise ValueError(f"{eid}: off-tree expression has no recorded retrieval and source")
    units = distinct_strings(row.get("units", []), "units")
    reviewed = distinct_strings(row.get("reviewed", []), "reviewed")
    gaps, bindings = row.get("gaps", {}), row.get("bindings", {})
    if (bool(units) != bool(row.get("unit_basis", "").strip())
            or not (set(reviewed) | set(gaps) | set(bindings)) <= set(units)
            or set(reviewed) & set(gaps) or any(not message.strip() for message in gaps.values())):
        raise ValueError(f"{eid}: invalid unit roster, binding, review or gap")
    volumes = volume_assignments(root, row, library, units) if "volumes" in row else {}
    volume_passages = {}
    anthology = row.get("review_constituents", False)
    if not isinstance(anthology, bool):
        raise ValueError(f"{eid}: review_constituents must be boolean")
    if anthology and scope is None:
        scope = _catena_scope.Scope(root, works=library["works"])
    parts = reviewed_constituents(root, wid, library, containers, scope) if anthology else {}
    held_authors, withdrawn = attribution_holds or {}, withdrawn or {}
    accepted_holds = set()
    passages, evidence, registered_text = {}, {}, set()
    by_locus = defaultdict(list)
    path = (root / edition["path"]).parent
    for source in sorted(path.glob("passages/*.toml")):
        raw = source.read_bytes()
        record = tomllib.loads(raw.decode())
        pid = record["id"]
        if record["edition_id"] != eid:
            raise ValueError(f"{pid}: foreign edition")
        if not record.get("text"):
            continue
        registered_text.add(pid)
        if "inspected" not in record["states"]:
            continue
        passage_sha = hashlib.sha256(raw).hexdigest()
        if pid in native_reviews:
            finding = native_reviews[pid]
            if pid in non_exegetical or (anthology and pid in held_authors):
                raise ValueError(f"{pid}: conflicting dispositions for an edition-native Scripture passage")
            if (finding["passage_sha256"] != passage_sha or finding["work_id"] != wid
                    or finding["edition_id"] != eid or finding["locus"] != record["locus"]
                    or "verified" not in record["states"] or not finding["addresses"]
                    or (pid in edges and edges[pid]["work_id"] != wid)):
                raise ValueError(f"{pid}: stale or foreign edition-native Scripture review")
            evidence[pid] = {"canonical": edges[pid], "native": finding} if pid in edges else finding
        elif not anthology and pid in edges and edges[pid]["work_id"] == wid and "verified" in record["states"]:
            evidence[pid] = edges[pid]
        elif anthology and pid in edges and "verified" in record["states"]:
            edge = edges[pid]
            part = parts.get(edge["work_id"])
            if edge.get("constituent_of") != eid or part is None or pid in held_authors:
                raise ValueError(f"{pid}: unverified anthology edition, constituent or source author")
            evidence[pid] = {"canonical": edge, "containment": part}
        elif anthology and pid in held_authors:
            finding = held_authors[pid]
            if (pid in edges or pid in non_exegetical or "verified" not in record["states"]
                    or finding["passage_sha256"] != passage_sha or not finding["basis"].strip()
                    or finding["disposition"] != "unresolved-author-or-work"):
                raise ValueError(f"{pid}: stale or conflicting anthology attribution hold")
            accepted_holds.add(pid)
            evidence[pid] = finding
        elif pid not in edges and pid in non_exegetical:
            finding = non_exegetical[pid]
            if finding["passage_sha256"] != passage_sha or not finding["basis"].strip():
                raise ValueError(f"{pid}: stale or unsupported non-exegetical disposition")
            evidence[pid] = finding
        elif pid not in edges and pid in withdrawn and "verified" in record["states"]:
            # It was read against its original. The Catena shows a better translation instead.
            evidence[pid] = {"disposition": "withdrawn-translation", "replaced_by": withdrawn[pid]["replaced_by"]}
        else:
            continue
        if volumes:
            volume_passages[pid] = record
        passages[pid] = passage_sha
        by_locus[record["locus"]].append(pid)
    by_unit = {}
    for unit in units:
        pids = distinct_strings(bindings.get(unit, by_locus[unit]), f"{eid} {unit}")
        if any(pid not in passages for pid in pids):
            raise ValueError(f"{eid}: {unit} binds a passage without reviewed text and an admitted edge or pinned disposition")
        if volumes and any(not passage_uses_volume(root, volume_passages[pid], library, volumes[unit]) for pid in pids):
            raise ValueError(f"{eid}: {unit} binds a passage outside its declared source volume")
        by_unit[unit] = [(pid, passages[pid]) for pid in sorted(pids)]
    if any(not by_unit[unit] for unit in reviewed):
        raise ValueError(f"{eid}: reviewed unit lacks inspected text and a verified disposition")
    if units and len(reviewed) == len(units):
        unassigned = registered_text - {pid for ids in by_unit.values() for pid, _ in ids}
        if unassigned:
            raise ValueError(f"{eid}: reviewed roster omits edition passage(s) {sorted(unassigned)}")
    if reviewed or "review_sha256" in row:
        expected = review_digest(reviewed, by_unit, evidence, row["volumes"] if volumes else digest)
        if not reviewed or expected != row.get("review_sha256"):
            raise ValueError(f"{eid}: stale unit review checksum; current evidence for the declared reviewed units: {expected}")
    pending = [u for u in units if u not in reviewed and u not in gaps]
    return {
        **{key: row[key] for key in ("work_id", "edition_id", "role", "artifact_id", "sha256", "basis")},
        "language": edition["language"], "storage": manifest["storage"],
        "source": manifest.get("source_url") or manifest.get("path"),
        **({"delivery_state": delivery_state} if delivery_state is not None else {}),
        "segment_id": row.get("segment_id"), "unit_basis": row.get("unit_basis"),
        **({"volumes": row["volumes"]} if volumes else {}),
        "units": units, "admitted": {u: [pid for pid, _ in ids if pid in edges] for u, ids in by_unit.items() if any(p in edges for p, _ in ids)},
        "native_admitted": {u: [native_reviews[pid] for pid, _ in ids if pid in native_reviews]
                            for u, ids in by_unit.items() if any(p in native_reviews for p, _ in ids)},
        "non_exegetical": {u: [pid for pid, _ in ids if pid in non_exegetical] for u, ids in by_unit.items() if any(p in non_exegetical for p, _ in ids)},
        **({"withdrawn": gone} if (gone := {u: [pid for pid, _ in ids if pid in withdrawn] for u, ids in by_unit.items()
                                            if any(p in withdrawn for p, _ in ids)}) else {}),
        **({"attribution_held": {u: [pid for pid, _ in ids if pid in accepted_holds]
                                  for u, ids in by_unit.items() if any(pid in accepted_holds for pid, _ in ids)}}
           if anthology else {}),
        "reviewed": reviewed, "gaps": gaps, "pending": pending,
        "state": ("all-source-units-reviewed-with-attribution-holds" if accepted_holds and units and len(reviewed) == len(units)
                  else "all-units-and-edges-verified" if units and len(reviewed) == len(units)
                  else "whole-source-acquired"),
    }


def paragraph_concordance(root, artifact, library, expressions):
    manifest = read_toml(root / artifact["path"])
    data = read_toml(root / manifest["path"])
    if data.get("schema") != 1 or manifest["edition_id"] != data.get("latin_edition_id"):
        raise ValueError(f"{manifest['id']}: unknown concordance schema or owning edition")
    sides = {}
    for language in ("latin", "english"):
        eid = data[f"{language}_edition_id"]
        aid = data[f"{language}_artifact_id"]
        expression = expressions.get(eid, {})
        if (expression.get("work_id") != data["work_id"] or expression.get("artifact_id") != aid
                or expression.get("sha256") != data[f"{language}_sha256"]):
            raise ValueError(f"{manifest['id']}: stale {language} expression")
        source = read_toml(root / library["artifacts"][aid]["path"])
        lines = (root / source["path"]).read_text(encoding="utf-8").splitlines()
        edition = (root / library["editions"][eid]["path"]).parent
        records = [read_toml(p) for p in (edition / "passages").glob("*.toml")]
        sides[language] = (expression, lines, {p["id"]: p for p in records})
    latin, latin_lines, latin_records = sides["latin"]
    english, english_lines, english_records = sides["english"]
    rows = data["correspondences"]
    if ([r["english_locus"] for r in rows] != english["units"] or
            [r["latin_paragraph_line"] for r in rows] != list(range(1, len(latin_lines) + 1))):
        raise ValueError(f"{manifest['id']}: incomplete paragraph concordance")
    latin_units = {**latin["admitted"], **latin["non_exegetical"]}
    english_units = {**english["admitted"], **english["non_exegetical"]}
    previous_print_end = (0, 0)
    previous_english_end = 0
    for row in rows:
        line, chapter, unit = row["latin_paragraph_line"], row["latin_chapter"], row["english_locus"]
        first, last = row["english_text_lines"]
        pid = row["english_passage_id"]
        start, end = tuple(row["latin_print_start"]), tuple(row["latin_print_end"])
        if (len(start) != 2 or len(end) != 2 or min(*start, *end) < 1 or not previous_print_end < start <= end
                or not previous_english_end < first <= last <= len(english_lines)
                or not latin_lines[line - 1].startswith(row["latin_incipit"])
                or not latin_lines[line - 1].endswith(row["latin_explicit"])
                or not any(a <= line <= b for lid in latin_units.get(chapter, [])
                           for a, b in latin_records[lid]["physical_line_ranges"])
                or pid not in english_units.get(unit, [])
                or not any(a <= first <= last <= b for a, b in english_records[pid]["physical_line_ranges"])
                or not english_lines[first - 1].startswith(f"({unit})")):
            raise ValueError(f"{manifest['id']}: inconsistent Latin or English bounds for {unit}")
        previous_print_end, previous_english_end = end, last
    return {"artifact_id": manifest["id"], "path": manifest["path"], "correspondences": len(rows)}


def action(row):
    if row["scope"] == "excluded":
        return "excluded"
    if row["scope"] != "eligible":
        return "review-author-standing"
    expressions = row["expressions"]
    if any(x["pending"] for x in expressions):
        return "review-native-unit"
    if any(x.get("attribution_held") for x in expressions):
        return "review-constituent-attributions"
    if any(not x["units"] for x in expressions):
        return "enumerate-native-units"
    if any(x["gaps"] for x in expressions):
        return "resolve-recorded-gap"
    if expressions:
        roles = {x["role"] for x in expressions}
        if "original-english" in roles or {"original", "english-translation"} <= roles:
            return "all-requested-expressions-verified"
        if "original" not in roles:
            return "acquire-original"
        if any(f["language"] == "en" and f["finding"] in {"none-published", "no-verified-translation", "in-copyright"}
               for f in row.get("translation_findings", [])):
            return "original-verified-english-gap"
        return "locate-english-expression"
    if row.get("work_id") and (row["artifact_storage"] or row["segment_count"] or row["registered_passages"]):
        return "inspect-registered-edition"
    if row.get("ambiguity") or row["holding_candidates"]:
        return "review-identity"
    if any(b.get("witnesses") for b in row["books"].values()) or row["containers"]:
        return "inspect-located-witness"
    return "locate-complete-edition"


def catalogue_leads(directory):
    """Read documented searches independently of voted book and chapter leads."""
    for path in sorted(directory.glob("*.json")):
        audit = json.loads(path.read_bytes())
        if "catalogue_leads" not in audit:
            continue
        if audit.get("schema") != "triptych-commentary-acquisition/v1":
            raise ValueError(f"{path.name}: unknown catalogue acquisition schema")
        sources = {}
        for source in audit["catalogues"]:
            if source["id"] in sources or not all(source.get(key) for key in
                    ("id", "title", "url", "checked_on", "query", "edition")):
                raise ValueError(f"{path.name}: incomplete or duplicate catalogue search")
            sources[source["id"]] = source
        for lead in audit["catalogue_leads"]:
            if not all(lead.get(key) for key in ("author", "title", "token", "bibliographic_locator",
                    "coverage_basis", "identity_limit", "rights_limit", "next_action")):
                raise ValueError(f"{path.name}: incomplete catalogue lead")
            ids = distinct_strings(lead["source_ids"], "source_ids")
            if not ids or any(key not in sources for key in ids):
                raise ValueError(f"{path.name}: catalogue lead has no matching search")
            yield lead, {"audit": path.name, **lead, "searches": [sources[key] for key in ids]}


def report(root=_catena.ROOT, *, book=None, work=None):
    root = Path(root)
    canon = _canon.books(root)
    by_name = {b["name"]: b["token"] for b in canon}
    tokens = [b["token"] for b in canon]
    if book and book not in tokens:
        raise ValueError(f"unknown canonical book token {book}")
    holdings = _containment.Holdings(root)
    library = holdings.library
    scope = _catena_scope.Scope(root, works=library["works"])
    if scope.errors:
        raise ValueError("; ".join(scope.errors))
    def load(name):
        return _catena._load_yaml(root / BASE / name)

    names = Names(load("work-aliases.yaml"))
    index = load("passage-commentary-index.yaml")
    chapters = index["passages"]
    for chapter in chapters:
        for lead in chapter["works"]:
            if lead.get("work_id"):
                names.identify(lead["author"], lead["title"], lead["work_id"])
    genesis_groups = load("genesis-work-aliases.yaml")["groups"]
    # Some older Genesis searches differ only by a registered name for the
    # same author. Retain broader or disputed search groupings as candidates.
    for group in genesis_groups:
        observed = group["index_names"]
        if len(observed) < 2 or group.get("attribution_note"):
            continue
        people = {(scope.registry.for_name(n["author"]) or {}).get("id") for n in observed}
        titles = {folded(n["title"]) for n in observed}
        if None in people or len(people) != 1 or len(titles) != 1:
            continue
        forms = [names.resolve(n["author"], n["title"]) for n in observed]
        canonical = [form for form in forms if form[0].startswith("work.")]
        if len({form[0] for form in canonical}) > 1:
            continue
        _, author, title = (canonical or forms)[0]
        for n in observed:
            key = names.key(n["author"], n["title"])
            if key not in names.ambiguous and key not in names.groups:
                names.groups[key] = (author, title)
    witnesses = load("septuagint-book-witnesses.yaml")
    edges = {}
    for edge in _catena.load_edges(root)["fragments"]:
        pid = edge["passage_id"]
        if pid in edges or not _catena.fragment_extents(edge):
            raise ValueError(f"{pid}: duplicated or malformed admitted Scripture edge")
        edges[pid] = edge
    edition_map = defaultdict(list)
    artifact_storage = defaultdict(Counter)
    segment_count = Counter()
    for art in library["artifacts"].values():
        artifact_storage[art["edition_id"]][art["storage"]] += 1
    for seg in library["segments"].values():
        segment_count[seg["edition_id"]] += 1
    for eid, edition in library["editions"].items():
        edition_map[edition["work_id"]].append(eid)
    rows = {}

    def entry(identifier, author="", title=""):
        if identifier in rows:
            return rows[identifier]
        wid = None
        if identifier.startswith("work."):
            wid = identifier
            if wid not in library["works"]:
                raise ValueError(f"unknown canonical work {wid}")
            record = library["works"][wid]
            author, title = record["responsible"], record["title"]
            decision = scope.work_decision(wid)
        else:
            decision = scope.author_decision(author)
        row = rows[identifier] = dict(key=identifier, work_id=wid, author=author, title=title,
                                       scope=decision["status"], books={}, expressions=[], names=[],
                                       holding_candidates={}, containers=[], editions=sorted(edition_map[wid]))
        return row

    def mark(row, token):
        if token not in tokens:
            raise ValueError(f"unknown book {token}")
        return row["books"].setdefault(token, {})

    def lead_row(lead):
        source_name = (lead["author"], lead["title"])
        identifier, author, title = names.resolve(*source_name)
        row = entry(lead.get("work_id") or identifier, author, title)
        if list(source_name) not in row["names"]:
            row["names"].append(list(source_name))
        ambiguity = names.ambiguous.get(names.key(*source_name))
        if ambiguity:
            row["ambiguity"] = ambiguity
        return row

    audit = load("book-commentary-audit.yaml")
    catalogue = list(catalogue_leads(root / BASE / "acquisitions"))
    booked = {}
    for lead, _ in catalogue:
        titles = distinct_strings(lead.get("book_attribution_titles", []), "book_attribution_titles")
        if titles:
            record = library["works"].get(lead.get("work_id"), {})
            registered = {record.get("title"), *record.get("alternate_titles", [])}
            if lead["author"] != record.get("responsible") or not set(titles) <= registered:
                raise ValueError(f"{lead['title']}: book attribution lacks a matching registered name")
        for title in titles:
            key = (lead["token"], lead["author"], title)
            if booked.setdefault(key, lead["work_id"]) != lead["work_id"]:
                raise ValueError(f"{key}: conflicting book attribution identities")
    unused = set(booked)
    for block in audit["books"]:
        for lead in block["works"]:
            key = (block["token"], lead["author"], lead["title"])
            if key in booked:
                existing, _, _ = names.resolve(lead["author"], lead["title"])
                if (names.key(lead["author"], lead["title"]) in names.ambiguous
                        or existing.startswith("work.") and existing != booked[key]):
                    raise ValueError(f"{key}: attribution conflicts with the reviewed identity")
                lead = {**lead, "work_id": booked[key]}
                unused.discard(key)
            b = mark(lead_row(lead), block["token"])
            b["book_attributions"] = b.get("book_attributions", 0) + 1
    if unused:
        raise ValueError(f"catalogue names missing from book attributions: {sorted(unused)}")
    for lead, evidence in catalogue:
        mark(lead_row(lead), lead["token"]).setdefault("catalogue_leads", []).append(evidence)
    for chapter in chapters:
        name, number = chapter["passage"].rsplit(" ", 1)
        token = by_name[name]
        for lead in chapter["works"]:
            b = mark(lead_row(lead), token)
            field = "numbering_unresolved" if chapter.get("numbering") else "chapter_leads"
            b.setdefault(field, []).append(int(number))
    # The older Genesis survey records live catalogue attempts. Its candidate
    # titles may refer to unrelated books: preserve the search result as a lead.
    survey = {r["id"]: r for r in load("genesis-availability-survey.yaml")["works"]}
    for group in genesis_groups:
        for observed in group["index_names"]:
            b = mark(lead_row(observed), "Gen")
            group_id = group["id"]
            found = survey[group_id]
            search = b.setdefault("genesis_availability_survey", {})[group_id] = {
                k: found[k] for k in ("reachable", "best_candidates") if k in found}
            alternatives = {names.resolve(n["author"], n["title"])[0] for n in group["index_names"]}
            if len(alternatives) > 1:
                search["possible_aliases"] = sorted(alternatives)
            if group.get("attribution_note"):
                search["attribution_note"] = group["attribution_note"]
    for token, block in witnesses["books"].items():
        for item in block["witnesses"]:
            witness = witnesses["witnesses"][item["id"]]
            b = mark(lead_row(witness), token)
            b.setdefault("witnesses", []).append({k: item[k] for k in ("id", "status", "locator", "url")})
    for pid, edge in edges.items():
        for token in {span.token for span in _catena.fragment_extents(edge)}:
            mark(entry(edge["work_id"]), token).setdefault("admitted_passages", []).append(pid)
    for (wid, token), extent in _coverage.extents(root).items():
        mark(entry(wid), token)["work_extent"] = extent.within
    for wid, record in library["works"].items():
        if record["work_type"] in SCRIPTURAL_TYPES:
            entry(wid)
    translation_data = _catena.load_absences(root)
    for row in [*translation_data["absences"], *translation_data.get("also_found", [])]:
        entry(row["work_id"]).setdefault("translation_findings", []).append(
            {key: str(row[key]) for key in ("language", "finding", "checked_on", "reason", "note", "acquisition") if key in row})
    reviews = _catena._load_yaml(root / _catena_audit.REVIEW_PATH)["reviews"]
    attribution_holds = {r["passage_id"]: r for r in reviews if r["disposition"] == "unresolved-author-or-work"}
    non_exegetical = {r["passage_id"]: r for r in reviews
                      if r["disposition"] in SETTLED}
    native_reviews = _septuagint.Catalogue(root).native_reviews_by_passage()
    withdrawn = _catena_notes.load(root).withdrawn
    receipt = read_toml(root / REGISTER)
    if receipt["schema"] != 1:
        raise ValueError(f"{REGISTER}: unsupported schema")
    seen_editions = set()
    for expression in receipt["expressions"]:
        eid = expression["edition_id"]
        if eid in seen_editions:
            raise ValueError(f"{eid}: expression recorded twice")
        seen_editions.add(eid)
        entry(expression["work_id"])["expressions"].append(expression_progress(
            root, expression, library, edges, non_exegetical, native_reviews, containers=holdings.containers,
            scope=scope, attribution_holds=attribution_holds, withdrawn=withdrawn))

    for artifact in library["artifacts"].values():
        if artifact["artifact_type"] == "latin-english-paragraph-concordance":
            row = entry(library["editions"][artifact["edition_id"]]["work_id"])
            expressions = {e["edition_id"]: e for e in row["expressions"]}
            row.setdefault("concordances", []).append(paragraph_concordance(root, artifact, library, expressions))

    # Containment records can name a work within another work; return the
    # documented locator and tentative identity without collapsing either row.
    containers = defaultdict(list)
    for container in holdings.containers:
        for part in container.get("constituents", []):
            if part.get("author") and part.get("title"):
                key = names.resolve(part["author"], part["title"])[0]
                value = {"id": container["id"], **{k: part[k] for k in ("locator", "whole", "work_id") if k in part}}
                containers[key].append(value)
                if part.get("work_id"):
                    containers[part["work_id"]].append(value)
    for row in list(rows.values()):
        for author, title in row["names"]:
            author, title = names.display(author, title)
            for candidate, reasons in holdings.library_works(author, title, None).items():
                if candidate != row["work_id"]:
                    row["holding_candidates"][candidate] = reasons
                    entry(candidate).setdefault("candidate_for", []).append(row["key"])
    for row in rows.values():
        row["containers"] = list({json.dumps(c, sort_keys=True): c for c in containers[row["key"]]}.values())
        row["artifact_storage"] = dict(sum((artifact_storage[e] for e in row["editions"]), Counter()))
        row["segment_count"] = sum(segment_count[e] for e in row["editions"])
        if "candidate_for" in row:
            row["candidate_for"] = sorted(set(row["candidate_for"]))
        row["registered_passages"] = sum(library["editions"][eid]["passages"] for eid in row["editions"])
        if row["expressions"]:
            row["source_state"] = "whole-expression-acquired"
        elif row["registered_passages"] or row["artifact_storage"] or row["segment_count"]:
            row["source_state"] = "registered-holding-extent-unreviewed"
        elif row["work_id"]:
            row["source_state"] = "catalogued-work"
        else:
            row["source_state"] = "bibliographic-lead"
        row["next_action"] = action(row)
        row["names"].sort()
        for b in row["books"].values():
            for key in ("chapter_leads", "numbering_unresolved", "admitted_passages"):
                if key in b:
                    b[key] = sorted(set(b[key]))
    if work and work not in rows:
        raise ValueError(f"unknown acquisition key {work}")
    selected = [r for r in rows.values() if (not book or book in r["books"]) and (not work or work == r["key"])]
    if book and work and not selected:
        raise ValueError(f"{work} has no recorded association with {book}")
    selected.sort(key=lambda r: (PRIORITIES.index(r["next_action"]), r["author"].casefold(), r["title"].casefold(), r["key"]))
    books = []
    for b in canon:
        token = b["token"]
        if book and token != book:
            continue
        members = [r for r in selected if token in r["books"]]
        if work and not members:
            continue
        spans = []
        for member in members:
            for pid in member["books"][token].get("admitted_passages", []):
                edge = edges[pid]
                spans.append((edge["work_id"], [e for e in _catena.fragment_extents(edge) if e.token == token]))
        _, counts = _catena_audit.book_coverage(root, b, spans)
        books.append({"token": token, "name": b["name"], "testament": b["testament"],
                      "verses_by_work_count": counts,
                      "queue_entries": len(members), "registered_works": sum(bool(r["work_id"]) for r in members),
                      "admitted_passages": sum(len(r["books"][token].get("admitted_passages", [])) for r in members),
                      "scope": dict(Counter(r["scope"] for r in members)),
                      "next": next((r["key"] for r in members if r["scope"] == "eligible" and r["next_action"] not in {"all-requested-expressions-verified", "original-verified-english-gap"}), None)})
    return {"schema": SCHEMA, "status": "ok", "books": books,
            "totals": {"books": len(books), "queue_entries": len(selected),
                       "registered_works": sum(bool(r["work_id"]) for r in selected),
                       "book_attributions": sum(b.get("book_attributions", 0) for r in selected for t, b in r["books"].items() if not book or t == book),
                       "whole_expressions": sum(len(r["expressions"]) for r in selected),
                       "verified_expressions": sum(x["state"] == "all-units-and-edges-verified" for r in selected for x in r["expressions"]),
                       "scope": dict(Counter(r["scope"] for r in selected)),
                       "actions": dict(Counter(r["next_action"] for r in selected))},
            "works": selected}


def collection_register(root, payload, output):
    """Book-level discovery evidence and current holdings from the complete queue."""
    books = {b["token"]: b for b in payload["books"]}
    searches = defaultdict(list)
    for path in sorted((root / BASE / "acquisitions").glob("*.json")):
        audit = json.loads(path.read_bytes())
        if "queue_review" not in audit:
            continue
        review = audit["queue_review"]
        command = shlex.split(review["command"])
        position = command.index("--book") if command.count("--book") == 1 else -1
        token = command[position + 1] if 0 <= position < len(command) - 1 else None
        rows = review["rows"]
        if (token not in books or not audit.get("catalogues") or not audit.get("bound")
                or len(rows) != review["totals"]["queue_entries"]
                or len({row["key"] for row in rows}) != len(rows)):
            raise ValueError(f"{path.name}: book search lacks a canonical book, bounded sources or a complete queue roster")
        day = date.fromisoformat(audit["audited_on"]).isoformat()
        searches[token].append(f"[{day}]({os.path.relpath(path, output.parent)})")

    verified = defaultdict(Counter)
    for work in payload["works"]:
        roles = {edition["role"] for edition in work["expressions"]
                 if edition["state"] == "all-units-and-edges-verified"}
        for token in work["books"]:
            if roles & {"original", "original-english"}:
                verified[token]["original"] += 1
            if roles & {"english-translation", "original-english"}:
                verified[token]["english"] += 1

    lines = [
        "# Catena collection by book", "",
        "[Verse counts by number of works](#verse-counts-by-number-of-works) · "
        "[Old Testament](#old-testament) · [New Testament](#new-testament)", "",
        f"Dated catalogue searches cover {len(searches)} of {len(books)} books. Each link gives the sources searched, "
        "the prior queue, the identities reviewed and the limits of that search.", "",
        "The queue includes distinct works and unresolved bibliographic identities. Pending standing means that the "
        "author’s eligibility still requires review. The original and English columns count works with a complete "
        "edition whose native units and Scripture links have been checked. A work can count in several books. "
        "The fragment column counts the held texts with Clementine verse links in each book. "
        "Each language version of a passage counts separately.", "",
        "Use `tools/tpt commentary-work-index queue --book Gen` with the token shown in the table to read the "
        "work-level evidence, outstanding acquisition actions and recorded translation limits.", "",
    ]
    lines.extend([
        "## Verse counts by number of works", "",
        "Read the **one work** column to find where a second commentary would help the most. "
        "Each printed Clementine verse counts once. Multiple excerpts and translations of the same work "
        "count as one work. A passage may cover a verse as part of a wider argument. "
        "The counts measure the reach of the recorded passages. The depth of explanation varies.", "",
        "| Book | Verses | No work | One work | Two works | Three or more |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ])
    totals = Counter()
    def verse_row(name, counts):
        total = sum(counts.values())
        zero, one, two = (counts.get(str(n), 0) for n in range(3))
        return f"| {name} | {total} | {zero} | {one} | {two} | {total - zero - one - two} |"
    def priority(b):
        counts = b["verses_by_work_count"]
        return tuple(-counts.get(str(n), 0) for n in range(3))
    for item in sorted(books.values(), key=priority):
        counts = item["verses_by_work_count"]
        lines.append(verse_row(item["name"], counts))
        totals.update(counts)
    lines.extend([verse_row("**All books**", totals), ""])
    for testament, title in (("old", "Old Testament"), ("new", "New Testament")):
        lines.extend([f"## {title}", "",
                      "| Book | Catalogue search | Queued | Eligible | Pending standing | Excluded | Verified original | Verified English | Fragments |",
                      "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"])
        for token, book in books.items():
            if book["testament"] != testament:
                continue
            search = ", ".join(searches.get(token, ())) or "Pending"
            lines.append(f"| {book['name']} (`{token}`) | {search} | {book['queue_entries']} | "
                         f"{book['scope'].get('eligible', 0)} | {book['scope'].get('unreviewed', 0)} | "
                         f"{book['scope'].get('excluded', 0)} | {verified[token]['original']} | {verified[token]['english']} | {book['admitted_passages']} |")
        lines.append("")
    return "\n".join(lines)


def render(payload, *, focused):
    totals = payload["totals"]
    print(f"Books {totals['books']}  |  acquisition entries {totals['queue_entries']}  |  "
          f"registered works {totals['registered_works']}  |  whole expressions {totals['whole_expressions']}")
    if not focused:
        for book in payload["books"]:
            print(f"  {book['token']:<6} {book['queue_entries']:>3} entries  {book['admitted_passages']:>4} admitted  {book['next'] or 'no eligible lead'}")
    else:
        for row in payload["works"]:
            print(f"{row['next_action']}  {row['author']} — {row['title']}  [{row['key']}]")
            for token, facts in row["books"].items():
                for lead in facts.get("catalogue_leads", []):
                    print(f"  {token} • {lead['bibliographic_locator']}")
                    print(f"  {lead['next_action']}")
            for exp in row["expressions"]:
                print(f"  {exp['role']} ({exp['language']}, {exp['storage']}): {exp['state']}, {exp['source']}")
                for number, volume in enumerate(exp.get("volumes", []), 1):
                    print(f"  volume {number}: {volume['artifact_id']} ({volume['units'][0]} through {volume['units'][-1]})")
                if exp["units"]:
                    print(f"  {len(exp['reviewed'])}/{len(exp['units'])} units signed off; next: {', '.join(exp['pending'][:5]) or 'none'}")
                if exp.get("attribution_held"):
                    print(f"  {len(exp['attribution_held'])} native units held for constituent attribution")
                for unit, findings in exp["native_admitted"].items():
                    for finding in findings:
                        for address in finding["addresses"]:
                            print(f"  {unit}  {address['member']} {address['chapter']}:{address['verse']} "
                                  f"(row {address['ordinal']}, {address['evidence']})")
                for unit, reason in exp["gaps"].items():
                    print(f"  {unit} — {reason}")
            for concordance in row.get("concordances", []):
                print(f"  Latin–English concordance ({concordance['correspondences']} paragraphs): {concordance['path']}")
            if row["next_action"] == "original-verified-english-gap":
                for finding in row.get("translation_findings", []):
                    if finding["language"] == "en":
                        print(f"  English: {finding['finding']}")
