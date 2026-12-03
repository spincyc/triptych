#!/usr/bin/env python3
"""Count and index the prayers of the 1962 Roman Missal.

Run from the repository root:

    python3 src/claude/articles/faith/what-the-church-asks/research/prayers.py

Reads   src/sources/calendars/roman-1962/propers.yaml
        petitions.tsv   (the hand reading: what each prayer asks)
Writes  prayers.tsv     (every distinct prayer, with the Masses that use it)
        counts.txt      (every number used in the article)

The script counts. It does not decide what a prayer asks: those judgments were
made by reading each prayer and are kept in petitions.tsv.
"""
import collections
import csv
import difflib
import pathlib
import re
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
PROPERS = pathlib.Path("src/sources/calendars/roman-1962/propers.yaml")

KINDS = {
    "Collect": "Collect",
    "Oratio": "Collect",  # the further prayers before the Epistle on Ember days
    "Secret": "Secret",
    "Postcommunion": "Postcommunion",
    "Oratio super populum": "Over the people",
}
CONCLUSION = re.compile(
    r"[\s,.:;]*\b(?:Per (?:eumdem |eundem )?(?:Dominum|Christum)\b.*"
    r"|Qui (?:vivis|tecum|cum eodem)\b.*)$",
    re.S,
)
PETITIONS = {
    "F": "pardon and cleansing from sin",
    "D": "protection and deliverance",
    "H": "eternal life",
    "W": "to turn from sin, and to will and do what is right",
    "L": "love of God and of heavenly things",
    "T": "faith, truth and light",
    "P": "peace and unity",
    "J": "joy",
    "G": "help, grace or mercy, not further named",
    "A": "that the gift or the prayer be accepted",
    "E": "that the sacrament, fast or feast bear its fruit",
    "O": "that we ourselves become the offering",
    "B": "bodily health or some other need of this life",
    "C": "for the Church, her shepherds, or the conversion of others",
    "Q": "for the dead",
    "S": "to be helped by a saint's prayers or merits",
    "M": "to follow a saint's example, or the mystery kept",
    "K": "thanksgiving and praise",
    "0": "no request in words",
}
# Words that keep their capital in mid-sentence and are not saints' names.
NOT_NAMES = set(
    """deus dei deo deum domine dominus domini domino dominum iesu iesus iesum
    christi christus christo christum christe spiritus spiritum spiritu sancti
    sancto sanctum sancta pater patris patri filii filius filio filium unigeniti
    unigenitus unigenito unigenitum verbi verbum verbo ecclesia ecclesie
    ecclesiam trinitatis trinitas sacramentis sacramenta
    sacramentum israel moysen evangelii redemptor rex virginis virgo genetricis
    genitricis paschalia paschali paschalis pascha sanctorum agnum anglorum cor
    corde cordis cordium corpore corporis corpus cruce crucem cruci crucis
    familie nomine ordinem ordinis paschalem paraclitus passionis redemptorem
    resurrectionis sacramento salvator salvatorem salvatoris sanguine sanguinem
    sanguinis scripturis servorum sedis unitatem unitatis stigmata rosarii
    rosario rosarium slavonie saracenorum sinai indiarum indis transfixionem
    concordes fidelem antistitis apparitionem ascensione conversionem""".split()
)
# Titles and small words that change when a prayer is fitted to another saint.
TITLES = set(
    """n beati beato beatum beata beate beatam beatus beatis beatorum beatarum
    beatos beatas sancti sancto sanctum sancta sancte sanctam sanctis sanctorum
    sanctarum sanctos sanctas tui tuo tuum tuis tuorum tua tue tuam tuarum tuos
    tuas atque et ac eius eorum earum cuius quorum quarum ei eis nativitatis
    visitationis sociorum filiorum filiis virginum episcopo episcopi gloriosi
    gloriosa virgo virginis virgini virginem virgine genetrix genetricis
    genitricis genetrice""".split()
)


def plain(text):
    """Letters only, with the Missal's spelling variants made alike."""
    text = text.lower().replace("j", "i")
    for pair in ("ae", "oe", "æ", "œ"):
        text = text.replace(pair, "e")
    return " ".join(re.sub(r"[^a-z]", " ", text).split())


def season(section, mass):
    key = mass["key"]
    if section == "marian" or key.startswith("missa-de-s-maria") or key == "commune-festorum-bmv":
        return "Our Lady"
    if section in ("sanctoral", "common"):
        return "The dead" if "fidelium-defunctorum" in key else "The saints"
    if section == "christological":
        if key in ("pretiosissimi-sanguinis-domini-nostri-iesu-christi",
                   "transfiguratione-domini-nostri-iesu-christi",
                   "exaltatione-s-crucis"):
            return "After Pentecost"
        return "Advent" if key == "vigil-nativity-lord" else "Christmas and Epiphany"
    for start, name in (
        ("advent", "Advent"),
        ("septuagesima", "Septuagesima"),
        ("sexagesima", "Septuagesima"),
        ("quinquagesima", "Septuagesima"),
        ("resumed", "Christmas and Epiphany"),
        ("epiphany", "Christmas and Epiphany"),
    ):
        if key.startswith(start):
            return name
    if key in LENT:
        return "Lent and Passiontide"
    if key in EASTER:
        return "Easter to Pentecost"
    if key in PENTECOST:
        return "After Pentecost"
    return "Christmas and Epiphany"


SEASONS = [
    "Advent", "Christmas and Epiphany", "Septuagesima", "Lent and Passiontide",
    "Easter to Pentecost", "After Pentecost", "Our Lady", "The saints", "The dead",
]
LENT, EASTER, PENTECOST = set(), set(), set()


def load():
    data = yaml.load(PROPERS.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    sections = data["sections"]
    sections = list(sections.values() if isinstance(sections, dict) else sections)
    keys = [m["key"] for s in sections if s["kind"] == "seasonal" for m in s["masses"]]
    a, e, t = keys.index("ash-wednesday"), keys.index("easter-vigil"), keys.index("trinity")
    LENT.update(keys[a:e])
    EASTER.update(keys[e:t])
    PENTECOST.update(keys[t:])
    rows = []
    reprints, resumed = [], []
    for section in sections:
        for mass in section["masses"]:
            if mass["key"].startswith("resumed"):
                resumed.append((mass["key"], mass["takes_from"]["mass"]))
            groups = [("", mass["propers"])] if "propers" in mass else []
            groups += [(f["name"], f["propers"]) for f in mass.get("forms", [])]
            for form, propers in groups:
                seen = collections.Counter()
                after_secret = False
                for proper in propers:
                    kind = KINDS.get(proper["name"].split(" (")[0])
                    after_secret = after_secret or kind == "Secret"
                    if proper["name"] == "Oratio" and after_secret:
                        kind = "Over the people"  # Ember Saturday in Lent
                    borrowed = proper.get("takes_from", {})
                    if kind and "prints this prayer again" in borrowed.get("note", ""):
                        reprints.append((section["kind"], mass, kind, borrowed))
                    if not kind or not proper.get("text"):
                        continue
                    seen[proper["name"]] += 1  # an Ember Saturday has five called Oratio
                    ordinal = seen[proper["name"]]
                    text = " ".join(proper["text"].split())
                    body = CONCLUSION.sub("", text)
                    rows.append(
                        dict(
                            section=section["kind"], season=season(section["kind"], mass),
                            mass=mass["key"], form=form, kind=kind,
                            name=proper["name"] + (f" {ordinal}" if ordinal > 1 else ""),
                            body=body, plain=plain(body), printed=True,
                            to_son=bool(re.search(r"\b[Qq]ui vivis et regnas", text)),
                        )
                    )
    # A prayer that the data writes once and the Missal prints again in full.
    for kind_of_section, mass, kind, borrowed in reprints:
        source = next(r for r in rows if r["mass"] == borrowed["mass"]
                      and r["kind"] == kind and r["name"] == borrowed["proper"])
        rows.append({**source, "section": kind_of_section, "mass": mass["key"],
                     "season": season(kind_of_section, mass)})
    # The Third to Sixth Sundays after Epiphany, said again before the last Sunday.
    for key, source in resumed:
        rows += [{**r, "mass": key, "season": "After Pentecost", "printed": False}
                 for r in rows if r["mass"] == source]
    return rows


def saints_names(rows):
    """Capitalised words inside a sentence that are not in NOT_NAMES."""
    found = set()
    for row in rows:
        for m in re.finditer(r"(?<![.:;?!] )(?<!^)\b([A-Z][a-z]+)\b", row["body"]):
            found.add(plain(m.group(1)).replace(" ", ""))
    return found - NOT_NAMES


def different_words(a, b):
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(
        max(i2 - i1, j2 - j1)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes() if tag != "equal"
    )


def distinct(rows, allowed):
    """Group texts of one kind that differ, apart from a saint's name and
    title, by no more than `allowed` words. Copies are linked step by step, so
    two texts of one group may differ by more than that from each other."""
    names = saints_names(rows)
    texts = collections.OrderedDict()
    for row in rows:
        texts.setdefault((row["kind"], row["plain"]), []).append(row)
    items = list(texts.items())
    masked = [
        tuple(w for w in key[1].split() if w not in names and w not in TITLES)
        for key, _ in items
    ]
    parent = list(range(len(items)))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i, a in enumerate(masked):
        for j in range(i + 1, len(items)):
            b = masked[j]
            if items[i][0][0] != items[j][0][0] or abs(len(a) - len(b)) > allowed:
                continue
            if len(set(a) ^ set(b)) > 2 * allowed:
                continue
            if different_words(a, b) <= allowed:
                parent[root(j)] = root(i)
    groups = collections.OrderedDict()
    for i in range(len(items)):
        groups.setdefault(root(i), []).extend(items[i][1])
    order = ["seasonal", "christological", "marian", "sanctoral", "common"]
    out = [sorted(g, key=lambda r: (not r["printed"], order.index(r["section"]))) for g in groups.values()]
    out.sort(key=lambda g: order.index(g[0]["section"]))
    return len(items), collections.Counter(k for k, _ in texts), out


def address(row):
    return "|".join((row["kind"], row["mass"], row["form"], row["name"]))


def main():
    rows = load()
    lines = []
    say = lines.append
    wordings, by_kind, groups = distinct(rows, 2)
    say(f"prayers printed in these parts of the Missal\t{sum(r['printed'] for r in rows)}")
    say(f"distinct wordings\t{wordings}\t{dict(by_kind)}")
    for allowed in (0, 1):
        say(f"distinct prayers allowing {allowed} other words\t{len(distinct(rows, allowed)[2])}")
    say(f"DISTINCT PRAYERS (allowing 2 other words)\t{len(groups)}")
    kinds = collections.Counter(g[0]["kind"] for g in groups)
    for kind in ("Collect", "Secret", "Postcommunion", "Over the people"):
        say(f"  {kind}\t{kinds[kind]}")
    say(f"  Collects, Secrets and Postcommunions together\t{len(groups) - kinds['Over the people']}")

    codes = {}
    path = HERE / "petitions.tsv"
    if path.exists():
        for rec in csv.DictReader(path.open(encoding="utf-8"), delimiter="\t"):
            codes[rec["prayer"]] = rec["asks"]
    missing = [address(g[0]) for g in groups if address(g[0]) not in codes]
    if missing:
        print("\n".join(missing), file=sys.stderr)
        sys.exit(f"{len(missing)} prayers have no reading in petitions.tsv")

    with (HERE / "prayers.tsv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, delimiter="\t", lineterminator="\n")
        out.writerow(["number", "kind", "first_place", "proper", "to_the_son", "asks", "printed", "all_places", "latin"])
        for n, g in enumerate(groups, 1):
            r = g[0]
            out.writerow([
                n, r["kind"], r["mass"] + (f" ({r['form']})" if r["form"] else ""), r["name"],
                "yes" if r["to_son"] else "", codes[address(r)], sum(x["printed"] for x in g),
                " ".join(sorted({x["mass"] for x in g})), r["body"],
            ])

    say("")
    say("WHAT IS ASKED, BY KIND OF PRAYER (a prayer may ask several things)")
    head = ["Collect", "Secret", "Postcommunion", "Over the people"]
    say("\t".join(["asks", *head, "all"]))
    for c, label in PETITIONS.items():
        cells = [sum(c in codes[address(g[0])] for g in groups if g[0]["kind"] == k) for k in head]
        say("\t".join([f"{c} {label}", *map(str, cells), str(sum(cells))]))

    say("")
    say("WHAT IS ASKED, BY SEASON (a prayer counts once in each season that uses it)")
    seasons = {s: [g for g in groups if any(r["season"] == s for r in g)] for s in SEASONS}
    say("\t".join(["asks", *SEASONS]))
    say("\t".join(["prayers", *(str(len(seasons[s])) for s in SEASONS)]))
    for c, label in PETITIONS.items():
        say("\t".join([
            f"{c} {label}",
            *(str(sum(c in codes[address(g[0])] for g in seasons[s])) for s in SEASONS),
        ]))

    say("")
    say(f"addressed to the Son by their conclusion\t{sum(g[0]['to_son'] for g in groups)}")
    say("")
    say("MOST REPEATED PRAYERS")
    for g in sorted(groups, key=lambda g: -len(g))[:12]:
        say(f"{len(g)}\t{g[0]['kind']}\t{g[0]['mass']}\t{g[0]['body'][:70]}")

    asks = {id(g): codes[address(g[0])] for g in groups}
    season_collects = [
        g for g in groups
        if g[0]["kind"] == "Collect" and any(r["season"] in SEASONS[:6] for r in g)
    ]
    say("")
    say("CHECKS BEHIND PARTICULAR SENTENCES")
    for kind in ("Collect", "Secret", "Postcommunion", "Over the people"):
        n = sorted(len(g[0]["body"].split()) for g in groups if g[0]["kind"] == kind)
        say(f"median length in Latin words before the conclusion\t{kind}\t{n[len(n) // 2]}")
    say("Collects of the seasons (the first six columns)\t%d\tasking one or more of F D H W L\t%d" % (
        len(season_collects), sum(bool(set(asks[id(g)]) & set("FDHWL")) for g in season_collects)))
    lengths = sorted(len(g[0]["body"].split()) for g in season_collects)
    say(f"median length of those Collects, in Latin words before the conclusion\t{lengths[len(lengths) // 2]}")
    saints = [g for g in groups if any(r["season"] == "The saints" for r in g)]
    say(f"prayers used on saints' days or in the Commons\t{len(saints)}")

    def find(label, pattern):
        hits = [g for g in groups if re.search(pattern, g[0]["plain"])]
        say("")
        say(f"{label}\t{len(hits)}")
        for g in hits:
            say(f"  {g[0]['kind']}\t{g[0]['mass']}\t{g[0]['body']}")

    find("first person singular (ego, me, mihi, meus, rogo, precor)",
         r"\b(ego|me|mihi|mei|mecum|meus|mea|meum|meam|meae|mee|meo|meis|meos|meorum|meas|rogo|precor|deprecor|obsecro)\b")
    find("excita, stir up", r"\bexcita\b")
    find("sine te, sine quo: without thee", r"\bsine (te|quo)\b")
    find("quia: because, or (with conspicis) that", r"\bquia\b")
    find("riches", r"\bdiviti")
    find("to fast from sin", r"(culpa|vitiis|uitiis)( \w+){0,3} ieiun")
    say("")
    say("every prayer coded B: help for the body or for this life, each time with the soul or the life to come")
    for g in groups:
        if "B" in asks[id(g)]:
            say(f"  {g[0]['kind']}\t{g[0]['mass']}\t{g[0]['body']}")
    say("")
    alone = [g for g in groups if asks[id(g)] in ("D", "DS")]
    say(f"protection or deliverance and nothing more, unless a saint's help\t{len(alone)}")
    for g in alone:
        say(f"  {g[0]['kind']}\t{g[0]['mass']}\t{g[0]['body']}")
    say("")
    say("saints' texts that repeat a seasonal prayer with the saint's name put in")
    for g in groups:
        if g[0]["section"] == "seasonal":
            n = [r for r in g if r["section"] in ("sanctoral", "common", "marian", "christological")]
            if len(n) >= 4:
                say(f"  {len(n)}\t{g[0]['kind']}\t{g[0]['mass']}\t{g[0]['body']}")
    (HERE / "counts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
