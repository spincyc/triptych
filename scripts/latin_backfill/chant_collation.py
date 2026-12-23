"""Collate the 1962 Missal's sung propers with its public-domain antecedents.

    python3 scripts/latin_backfill/chant_collation.py WITNESSES DRAFT TABLE

DRAFT is a JSON list of chant slots, each with the wording a person has read on
the 1962 page image in `text`. For each, this finds the public-domain printings
whose text layer carries the same words in the same order, and writes TABLE,
the same rows with three fields added:

  witnesses  [[name, place], ...]  layers that carry every word;
  slips      {name: [[1962 word, layer's word], ...]}  places where that layer
             has another real word. An empty list is agreement. A filled one is
             recognition damage or a variant, and only a reader can say which;
  notes      what the other layers lack or add.

A row with no witness, or whose witnesses all have slips, is not ready to land:
read the printing in context, then either name it with a `context` sentence or
leave the slot unresolved. `resolve` may prefer a layer's word to a damaged 1962
one, so its opinion is only a draft; `slips` compares with the word on the page.

"Same words" is the project's 2026-09-03 rule: accents, ligatures, i/j, case,
pointing and received spellings are transformations and never decide a verdict.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
import json
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import chant_witnesses as witnesses  # noqa: E402
from chant_segments import ALLELUIA, CITATION, segments  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
CALENDAR = REPO / "src/sources/calendars/roman-1962/propers.yaml"
SLOTS = ("Introit", "Gradual", "Tract", "Alleluia", "Offertory", "Communion")
PUBLIC = ("mame22", "pustet62", "desclee89", "lasance45")
VERSE_MARK = re.compile(r"(?<![A-Za-z])(?:V|Y|¥|℣|X\^|Yf|y|f|7|If|T)(?:\.|(?=\s[A-Z]))")


def strip_apparatus(text: str) -> str:
    """Blank the printed citations and verse signs, keeping every position."""
    def blank(match: re.Match) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    text = CITATION.sub(blank, text)
    return VERSE_MARK.sub(blank, text)


def slot_of(name: str) -> str:
    for slot in SLOTS:
        if slot in name and "Prayer" not in name:
            return slot
    return ""


def chant_units(document: dict) -> list[dict]:
    """Every direct chant slot, with the PDF pages its Mass is recorded on."""
    out = []
    for section, body in document["sections"].items():
        for mass in body["masses"]:
            groups = [("", mass.get("propers"))]
            groups += [(f["name"], f.get("propers")) for f in mass.get("forms") or []]
            for form, propers in groups:
                pages = Counter()
                for proper in propers or []:
                    for text in re.findall(
                        r"(?:artifact|PDF)[^.;]{0,12}pp?\. ?(\d+)", str(proper.get("notes") or "")
                    ):
                        pages[int(text)] += 1
                seen: Counter = Counter()
                for index, proper in enumerate(propers or []):
                    seen[proper["name"]] += 1
                    slot = slot_of(proper["name"])
                    if not slot or "takes_from" in proper:
                        continue
                    out.append({
                        "section": section, "mass": mass["key"], "form": form,
                        "proper": proper["name"], "occurrence": seen[proper["name"]],
                        "index": index, "slot": slot, "source": proper.get("source"),
                        "incipit": proper.get("incipit") or "", "pages": sorted(pages),
                        "refs": [v.get("ref") or "" for v in proper.get("verses") or []],
                        "verses": proper.get("verses") or [], "name": mass["name"],
                        "text": proper.get("text"),
                    })
    return out


def settle(ops: list) -> list:
    """Drop chance matches of a letter or two far outside the chant itself."""
    def trim(ops: list, mirror: bool) -> list:
        if mirror:
            ops = ops[::-1]
        while True:
            seen = 0
            for n, (tag, i1, i2, j1, j2) in enumerate(ops[:12]):
                if tag == "equal":
                    seen += i2 - i1
                if seen > 6:
                    return ops[::-1] if mirror else ops
                if j2 - j1 >= 10 and tag != "equal":
                    rest = ops[n + 1:]
                    if not rest:
                        return ops[::-1] if mirror else ops
                    i = rest[0][2] if mirror else rest[0][1]
                    j = rest[0][4] if mirror else rest[0][3]
                    first = ops[0][2] if mirror else ops[0][1]
                    lost = ("delete", min(i, first), max(i, first), j, j)
                    ops = ([lost] if lost[2] > lost[1] else []) + rest
                    break
            else:
                return ops[::-1] if mirror else ops

    return trim(trim(list(ops), False), True)


def align(needle: str, stream: witnesses.Stream, size: int = 9) -> tuple[float, int, int, list]:
    """The place in `stream` that best carries `needle`, and the differences."""
    votes: Counter = Counter()
    for i in range(0, max(1, len(needle) - size + 1), 2):
        hits = stream.seeds.get(needle[i:i + size], ())
        if len(hits) > 400:
            continue
        for hit in hits:
            votes[(hit - i) // 24] += 1
    merged: Counter = Counter()
    for bucket, n in votes.items():
        merged[bucket] = n + votes.get(bucket + 1, 0) + votes.get(bucket - 1, 0)
    best = (0.0, 0, 0, [])
    for bucket, _ in merged.most_common(4):
        start = max(0, bucket * 24 - 60)
        window = stream.letters[start:start + len(needle) + 200]
        match = SequenceMatcher(None, needle, window, autojunk=False)
        ops = settle(match.get_opcodes())
        while ops and ops[0][0] == "insert":
            ops.pop(0)
        while ops and ops[-1][0] == "insert":
            ops.pop()
        if not ops:
            continue
        same = sum(o[2] - o[1] for o in ops if o[0] == "equal")
        extra = sum(o[4] - o[3] for o in ops if o[0] != "equal")
        score = (same - 0.5 * extra) / max(1, len(needle))
        if score > best[0]:
            best = (score, start + ops[0][3], start + ops[-1][4],
                    [(o[0], o[1], o[2], start + o[3], start + o[4]) for o in ops])
        if score > 0.995:
            break
    return best


def load_streams(root: Path) -> dict[str, witnesses.Stream]:
    streams = {}
    lines, pages = witnesses.mame_lines(root)
    text = strip_apparatus("\n".join(re.sub(r"[-¬]$", "", one) for one in lines)).split("\n")
    streams["mame22"] = witnesses.stream_of("mame22", text, pages)
    streams["mame22"].lines = lines
    for name in ("desclee89", "pustet62", "benz62", "lasance45"):
        lines = witnesses.witness_path(root, name).read_text(encoding="utf-8").split("\n")
        text = strip_apparatus("\n".join(re.sub(r"[-¬] *$", "", one) for one in lines)).split("\n")
        streams[name] = witnesses.stream_of(name, text)
        streams[name].lines = lines
    streams["bonn20"] = witnesses.bonn_stream(root, strip_apparatus)
    for stream in streams.values():
        stream.index()
    return streams


def lexicon(root: Path) -> set[str]:
    """Latin words, as letters: the Clementine Bible's and the 2004 Bonn setting's.

    Used only to tell a damaged reading from a different word.
    """
    seen: Counter = Counter()
    for chapter in (REPO / "src/sources/bibles/clementine-vulgate/chapters").rglob("*"):
        if chapter.is_file():
            for word in re.findall(r"[^\W\d_]+", chapter.read_text(encoding="utf-8")):
                seen[witnesses.bare(word)] += 2
    text = re.sub(r"-\n", "", witnesses.bonn_text(root))
    for word in re.findall(r"[^\W\d_]+", text):
        seen[witnesses.bare(word)] += 1
    return {word for word, n in seen.items() if n > 1 and word}


# --- Resolving one chant, word by word -------------------------------------

RECEIVED = (("oe", "ae"), ("caen", "cen"), ("milli", "mili"), ("obaed", "obed"), ("xs", "x"), ("mpt", "mt"), ("nct", "nt"), ("quot", "cot"), ("nqu", "mqu"),
            ("bracch", "brach"), ("adst", "ast"), ("adsp", "asp"), ("genitr", "genetr"),
            ("ntelli", "ntelle"), ("pene", "paene"), ("abici", "abiici"))


def received(word: str) -> str:
    """Fold the received spellings of one word: the target may print either."""
    for old, new in RECEIVED:
        word = word.replace(old, new)
    return word


def plain(text: str) -> str:
    """The calendar's declared orthography, except i/j: no accents, no ligatures."""
    import unicodedata
    for old, new in (("æ", "ae"), ("Æ", "Ae"), ("œ", "oe"), ("Œ", "Oe"), ("ǽ", "ae")):
        text = text.replace(old, new)
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


class Reading:
    """One segment of the target, as letters with word breaks and pointing."""

    def __init__(self, raw: str):
        self.letters: list[str] = []      # folded letters
        self.shown: list[str] = []        # what the layer prints for each letter ('' for a fold's tail)
        self.breaks: set[int] = {0}       # letter indexes that start a word in this layer
        self.before: dict[int, str] = {}  # pointing printed immediately before letter i
        self.sung = re.match(r"\W*(?:\d+ )?" + ALLELUIA + r"[,.]? ?" + ALLELUIA + r"[.,] ?[VYf]", raw) is not None
        self.capital: set[int] = set()    # capitals printed inside a run of letters
        self.paschal: set[int] = set()    # letters of a printed `(T. P. Alleluia.)`
        self.label: set[int] = set()      # letter indexes a printed `T. P.` stands before
        self.verse: set[int] = set()      # letter indexes a verse sign stands before
        # An accented vowel inside a word is often recognised as a figure or a
        # currency sign; put the letter back before anything reads the word.
        text = re.sub(r"(?<=[A-Za-z])[6](?=[a-z])|(?<=\b[A-Z])6", "o", raw)
        text = re.sub(r"(?<=[A-Za-z])[£&^](?=[a-z])", "e", text)
        text = re.sub(r"\bT\. ?P\.(?=[\s ]*A)", "\x02", text)
        season = False
        pending = ""
        space = True
        position = 0
        blank = CITATION.sub(lambda m: "\x01" * len(m.group(0)), text)
        while position < len(text):
            if blank[position] == "\x01":
                position += 1
                space = True
                continue
            mark = VERSE_MARK.match(blank, position)
            if mark and mark.group(0)[0] in "VY¥℣":
                self.verse.add(len(self.letters))
                position = mark.end()
                space = True
                continue
            char = text[position]
            if char == "\x02":
                self.label.add(len(self.letters))
                season = space = True
                position += 1
                continue
            if char in ")]":
                season = False
            if char in "-¬" and re.match(r"[-¬] *\n *", text[position:]):
                position += re.match(r"[-¬] *\n *", text[position:]).end()
                continue
            fold = witnesses.bare(char)
            if fold:
                if space:
                    self.breaks.add(len(self.letters))
                if pending:
                    self.before[len(self.letters)] = pending
                inside, pending, space = not space, "", False
                shown = plain(char)
                if shown.isupper() and inside and len(fold) == 1:
                    self.capital.add(len(self.letters))  # kept if the word turns out to start here
                    shown = shown.lower()
                for n, one in enumerate(fold):
                    if season:
                        self.paschal.add(len(self.letters))
                    self.letters.append(one)
                    self.shown.append(shown if len(fold) == 1 else shown[n:n + 1])
            elif char.isspace():
                space = True
            elif char in ",.:;?!()":
                pending += char
                space = True
            position += 1
        self.after = pending

    @property
    def text(self) -> str:
        return "".join(self.letters)


APPARATUS = re.compile(
    r"^(?:ps|psalmus|ibid|ibidem|et|v|y|vy|yi|iy|r|hic genuflectitur|isai|is|sap|eccli|matth|luc|ioann|io|act|"
    r"tob|dan|hebr|rom|phil|apoc|cant|exod|ex|deut|gen|cor|tim|reg|i|ii|l|ll|c|s|t|a|o|n|u|p|f|d|m)*$"
)


HEADING = re.compile(r"introitus|dominica|feriaquart|feriaquint|feriasex|sabbato|statio|graduale|tractus|offertorium|"
                     r"communio|sequentia|secreta|commune|festa|proprium|digitized|google|diexx|dies")


_SHAPES = str.maketrans({"c": "o", "e": "o", "d": "o", "l": "i", "t": "i", "f": "s", "h": "b", "v": "y"})


def one_slip(a: str, b: str) -> bool:
    """Whether two readings differ only as recognition confuses letters."""
    def shape(word: str) -> str:
        for old, new in (("ae", "e"), ("oe", "e"), ("z", "e"), ("x", "e"), ("ii", "u"), ("ti", "u"), ("rn", "m")):
            word = word.replace(old, new)
        return word.translate(_SHAPES)

    if a.endswith(("s", "a", "e")) and b.endswith("ae") and a.rstrip("s").rstrip("ae") == b[:-2]:
        return True  # `terras`, `terra`, `mes` for a damaged final ligature
    a, b = shape(a), shape(b)
    if a == b:
        return True
    long, short = (a, b) if len(a) > len(b) else (b, a)
    return len(long) == len(short) + 1 and any(long[:i] + long[i + 1:] == short for i in range(len(long)))


def spans(text: str, breaks: set[int]) -> list[tuple[int, int]]:
    marks = sorted(b for b in breaks if 0 <= b < len(text)) + [len(text)]
    return [(a, b) for a, b in zip(marks, marks[1:]) if b > a]


class Layer:
    """One other layer, laid against the target's letters."""

    def __init__(self, stream: witnesses.Stream, needle: str):
        self.name, self.stream = stream.name, stream
        self.score, self.begin, self.end, self.ops = align(needle, stream)
        size = len(needle)
        self.head: list[int | None] = [None] * (size + 1)  # where a word starting at i starts
        self.tail: list[int | None] = [None] * (size + 1)  # where a word ending at i ends
        for tag, i1, i2, j1, j2 in self.ops:
            if tag == "insert":
                self.head[i1] = j2
                if self.tail[i1] is None:
                    self.tail[i1] = j1
                continue
            for i in range(i1, i2 + 1):
                at = j1 + (i - i1) if tag == "equal" else j1 + round((i - i1) * (j2 - j1) / (i2 - i1))
                if self.tail[i] is None:
                    self.tail[i] = at
                if self.head[i] is None or i == i1:
                    self.head[i] = max(at, self.head[i] or 0)

    @property
    def page(self) -> int:
        return self.stream.place[self.begin][0] if self.ops else 0

    @property
    def last_page(self) -> int:
        return self.stream.place[max(self.begin, self.end - 1)][0] if self.ops else 0

    def word(self, a: int, b: int) -> str:
        i, j = self.head[a], self.tail[b]
        return "" if i is None or j is None or j <= i else self.stream.letters[i:j]

    def shown(self, a: int, b: int) -> list[str]:
        """The printed character behind each folded letter of the word."""
        i, j = self.head[a], self.tail[b]
        out, last = [], None
        for k in range(i, j):
            _, line, column = self.stream.place[k]
            char = plain(self.stream.lines[line][column])
            tail = last == (line, column)
            out.append(char[1:] if tail and len(char) > 1 else char[:1] if len(char) > 1 else "" if tail else char)
            last = (line, column)
        return out

    def broken(self, i: int) -> bool | None:
        """Whether this layer prints a word break before target letter i."""
        a, b = self.tail[i], self.head[i]
        if a is None or b is None or a < 1 or b >= len(self.stream.place):
            return None
        _, line, column = self.stream.place[a - 1]
        _, line2, column2 = self.stream.place[b]
        if line2 != line:
            return not self.stream.lines[line].rstrip().endswith(("-", "¬"))
        return column2 - column > 1 and not self.stream.lines[line][column + 1:column2].strip("-¬") == ""

    def extra(self, i: int) -> str:
        a, b = self.tail[i], self.head[i]
        return "" if a is None or b is None or b <= a else self.stream.letters[a:b]


def resolve(raw: str, streams: dict, lexicon: set[str], incipit: str = "") -> dict:
    """Collate one target segment, word by word, with every other layer."""
    # A display initial recognised on a line of its own.
    raw = re.sub(r"^((?:[^\w\n]*\n)*[^\w\n]*[A-Z])[ ]*\n(?=[a-z])", r"\1", raw)
    text = CITATION.sub("", re.sub(r"[-¬] *\n *", "", raw))
    bared = witnesses.bare(text)[:40]
    known = next(((junk, k) for junk in range(0, 9) for k in INITIALS if bared[junk:].startswith(k)), None)
    if known and not incipit:
        letters = [n for n, char in enumerate(text) for _ in witnesses.bare(char)]
        at = letters[known[0]]
        incipit = INITIALS[known[1]] + re.sub(r"\s+", " ", text[at:at + 40]).lstrip("℣V. ")
    if not incipit:
        incipit = first_words(raw, streams["bonn20"])
    sung = re.match(r"\W*(?:\w+ )?" + ALLELUIA, raw) is not None
    raw, restored = (raw, 0) if sung else opening(raw, incipit)
    target = Reading(raw)
    layers = {name: Layer(stream, target.text) for name, stream in streams.items()}
    layers = {name: one for name, one in layers.items() if one.score > 0.6}
    # Word breaks: the target's own spacing is unreliable, so the layers vote.
    # The layers set the display initial apart, so none may split the first word.
    breaks = {0}
    whole = min((b for b in target.breaks if b > 0), default=0)
    if target.text[:whole] in lexicon:
        restored = max(restored, whole - 1)
    for i in range(restored + 1 if restored else 1, len(target.letters)):
        votes = [one.broken(i) for one in layers.values()] + [i in target.breaks]
        votes = [v for v in votes if v is not None]
        if sum(votes) * 2 > len(votes) or (sum(votes) * 2 == len(votes) and i in target.breaks):
            breaks.add(i)
    # A verse sign or a printed `T. P.` always starts a word.
    breaks |= {i for i in target.label | target.verse if i < len(target.letters)}
    words = []
    for a, b in spans(target.text, breaks):
        own = target.text[a:b]
        readings = {name: one.word(a, b) for name, one in layers.items()}
        if a == 0 and own[:1]:
            # The layers lose or set apart the display initial, as the target does.
            readings = {n: own if r and len(own) > len(r) and own.endswith(r) and len(own) - len(r) <= 6 and (restored or len(own) - len(r) == 1)
                        else r for n, r in readings.items()}
        same = lambda x, y: bool(x) and received(x) == received(y)
        row = {"at": a, "end": b, "target": own, "readings": readings, "state": "", "word": own, "from": "cmaa62"}
        public = [n for n in PUBLIC if n in readings]
        others = Counter(received(r) for r in readings.values() if r)
        common = others.most_common(1)[0] if others else ("", 0)
        # A word every other layer damages towards, and two read whole.
        whole = Counter(received(r) for r in readings.values() if r in lexicon)
        rival = next((w for w, n in whole.most_common() if w != received(own) and n >= 2 and one_slip(own, w)
                      and n >= sum(same(r, own) for r in readings.values()) + 2
                      and sum(bool(r) and one_slip(r, w) for r in readings.values()) >= 4), "")
        if a in target.paschal and one_slip(own, "alleluia"):
            # The seasonal Alleluia the target prints in brackets; the older
            # books direct the same word by rubric and print it unevenly.
            row.update(state="paschal", word="alleluia")
            if own != "alleluia":
                row["from"] = "rule"
        elif own in ("v", "y") and common[1] < 3:
            row["state"] = "noise"
            target.verse.add(b)
        elif common[0] != received(own) and (common[1] >= 5 or common[1] >= 4 and one_slip(own, common[0])):
            # Every other layer reads one other word a slip away: `ilia`/`illa`.
            name = next(n for n in (*PUBLIC, "benz62", "bonn20") if received(readings.get(n, "")) == common[0])
            row.update(state="repaired", word=readings[name], **{"from": name})
        elif rival:
            name = next(n for n in (*PUBLIC, "benz62", "bonn20") if received(readings.get(n, "")) == rival)
            row.update(state="repaired", word=readings[name], **{"from": name})
        elif any(same(readings[n], own) for n in public):
            row["state"] = "agree"
        else:
            controls = [n for n in ("benz62", "bonn20") if n in readings]
            for n in public:
                if readings[n] and any(same(readings[n], readings[c]) for c in controls) and own not in lexicon:
                    row.update(state="repaired", word=readings[n], **{"from": n})
                    break
            else:
                near = [n for n in public if readings[n] and one_slip(readings[n], own)]
                if len(near) >= 2 and own in lexicon and any(same(readings[c], own) for c in controls):
                    row["state"] = "worn"  # every public layer is damaged here, and only damaged
                elif a == 0 and own in lexicon and not any(readings.values()):
                    row["state"] = "worn"  # the first word, lost with its initial in every layer
                elif not any(readings.values()) and len(own) <= 3:
                    row["state"] = "noise"
                elif len(own) <= 3 and all(len(r) == 0 for n, r in readings.items() if n != "benz62"):
                    row["state"] = "noise"
                else:
                    row["state"] = "open"
        words.append(row)
    # A damaged word can meet the same damage in one other layer (`sseculum`).
    for row in words:
        if row["state"] == "agree" and row["word"] not in lexicon and row["from"] == "cmaa62":
            if received(row["word"]) in {received(one) for one in row["readings"].values() if one in lexicon}:
                continue  # one received spelling for another: the target's stands
            better = Counter(r for r in row["readings"].values() if r in lexicon and one_slip(r, row["word"]))
            if better:
                word = better.most_common(1)[0][0]
                name = next(n for n, r in row["readings"].items() if r == word)
                row.update(state="repaired", word=word, **{"from": name})
    # Scraps after the last printed point, and stray single letters.
    for row in reversed(words):
        if len(row["target"]) > 2 or row["state"] in ("agree", "paschal") and any(row["readings"].values()) and len(row["target"]) > 1:
            break
        row["state"] = "noise"
    for row in words:
        if len(row["target"]) == 1 and (row["target"] not in "aeo" or row["state"] == "open" and not any(
                r == row["target"] for n, r in row["readings"].items() if n in PUBLIC or n == "bonn20")):
            row["state"] = "noise"
    carriers = []
    notes = []
    for name in PUBLIC:
        one = layers.get(name)
        if one is None:
            continue
        if name == "desclee89" and any(a <= one.page <= b for a, b in witnesses.DESCLEE_LATER_LEAVES):
            notes.append("desclee89: on a leaf later than 1889")
            continue
        faults, exact, total, slips = [], 0, 0, 0
        for row in words:
            if row["state"] in ("noise", "paschal"):
                continue
            total += 1
            got = row["readings"][name]
            if got and received(got) == received(row["word"]):
                exact += 1
            elif got and one_slip(got, row["word"]) and sum(
                received(r) == received(row["word"]) for n, r in row["readings"].items() if n != name
            ) >= 2:
                slips += 1  # damaged letters: two other layers read the target's word here
            elif got in lexicon or not got:
                faults.append(f"{row['word']}~{got or '-'}")
            elif SequenceMatcher(None, got, row["word"]).ratio() < 0.45:
                faults.append(f"{row['word']}~{got}")
        for row in words[1:]:
            extra = one.extra(row["at"])
            if extra and not APPARATUS.match(extra) and not (
                (HEADING.search(extra) or extra not in lexicon and not "alleluia" in extra and len(extra) < 9)
                and any(not other.extra(row["at"]) for n, other in layers.items() if n != name)
            ):
                faults.append(f"+{extra[:60]}")
        if total and not faults and exact / total >= 0.6:
            carriers.append(name)
        else:
            notes.append(f"{name} {exact}/{total}: " + "; ".join(faults[:6]))
    tails = {name: one.stream.letters[one.end:one.end + 12] for name, one in layers.items()}
    return {"tails": tails, "restored": restored, "target": target, "layers": layers, "words": words, "carriers": carriers, "notes": notes}


# Display initials read on the page images, for the chants whose calendar entry
# carries no incipit: the letters the layer keeps, and what the page has first.
INITIALS = {
    "acerdotes": "S", "ajoremhac": "M", "alusautem": "S", "apientiam": "S", "aritas": "C", "audate": "L",
    "audeamus": "G", "cceadvenit": "E", "ciocui": "S", "diligisme": "Si ", "editatio": "M", "enedicite": "B",
    "enidelibano": "V", "eniteadoremus": "V", "enitebenedicti": "V", "enitefilii": "V", "ermo": "S", "ermonibus": "S",
    "etimeas": "N", "eventre": "D", "exspectave": "M", "icitdominus": "D", "idicivitatem": "V", "ihiautem": "M",
    "ilexisti": "D", "imete": "T", "inite": "S", "ispersit": "D", "itientes": "S", "justimeditabitur": "Os ",
    "iustimeditabitur": "Os ", "lamaverunt": "C", "medioecclesiae": "In ", "mnibus": "O", "multaetribulationes": "",
    "nominejesu": "In ", "nominei": "In ", "ntret": "I", "oliteanxii": "N", "oquebar": "L", "ognovi": "C",
    "onfessio": "C", "orate": "R", "otexisti": "Pr", "piritus": "S", "principes": "Etenim sederunt ",
    "rotexisti": "P", "erribilis": "T", "scioveram": "N", "uncscio": "N", "sermonibus": "In ", "spersit": "Di",
    "squam": "Priu", "tabant": "S", "tatuit": "S", "ubumbra": "S", "uernatus": "P", "ultum": "V", "umclamarem": "D",
    "uscepimus": "S", "ustusnon": "J", "ustusut": "J", "veritatis": "Lex ", "virtutetua": "In ", "voluntate": "In ",
    "aetabitur": "L", "audensgaudebo": "G", "eusinnomine": "D", "extuli": "", "cclesia": "E",
}


def first_words(raw: str, typed: witnesses.Stream) -> str:
    """The chant's opening in the typed control, which keeps its initials."""
    needle = Reading(raw).text
    one = Layer(typed, needle)
    if one.score < 0.6:
        return ""
    _, line, _ = typed.place[one.begin]
    text = strip_apparatus(plain(typed.lines[line]))
    words = [w for w in re.findall(r"[^\W\d_]+", text)]
    body = needle[:40]
    best = ("", 0.0)
    for i in range(len(words)):
        for lost in range(0, 4):
            want = witnesses.bare("".join(words[i:i + 4]))[lost:]
            if len(want) < 6:
                continue
            for junk in range(0, 8):
                ratio = SequenceMatcher(None, want, body[junk:junk + len(want)], autojunk=False).ratio() - 0.02 * lost - 0.004 * junk
                if ratio > best[1]:
                    best = (" ".join(words[i:i + 4]), ratio)
    return best[0] if best[1] > 0.85 else ""


def opening(raw: str, incipit: str) -> tuple[str, int]:
    """Put back the display initial, which every layer sets apart or loses.

    The calendar's own incipit supplies it, and only where the letters after
    it follow in the layer; scraps of recognised ornament before it go.
    """
    text = CITATION.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), raw)
    text = re.sub(r"[-¬] *\n *", lambda m: "\x01" * len(m.group(0)), text)
    places = [(n, c) for n, char in enumerate(text) for c in witnesses.bare(char)]
    body = "".join(c for _, c in places)
    head = witnesses.bare(incipit)[:24]
    if len(head) < 5 or head.startswith("alleluia"):
        return raw, 0
    best = (0.0, 0, 0)
    for lost in range(0, 5):
        for junk in range(0, 14):
            want = head[lost:]
            ratio = SequenceMatcher(None, want, body[junk:junk + len(want)], autojunk=False).ratio()
            ratio -= 0.02 * lost + 0.004 * junk
            if ratio > best[0] + 1e-9:
                best = (ratio, lost, junk)
    ratio, lost, junk = best
    if ratio < 0.75 or (lost, junk) == (0, 0) or junk >= len(places):
        return raw, 0
    letters = [c for c in incipit if c.isalpha()]
    given = ""
    left = lost
    for char in incipit:
        if left <= 0:
            break
        given += char
        left -= len(witnesses.bare(char))
    if lost and lost < len(head):  # the lost letters may end a word
        rest = incipit[len(given):]
        given += " " if rest[:1] == " " else ""
    return given + raw[places[junk][0]:], len(given.split()[-1]) if lost and not given.endswith(" ") else 0


def spelled(result: dict) -> tuple[str, list[str]]:
    """The target's words in the calendar's orthography, with its pointing."""
    from orthography import normalise
    target, layers = result["target"], result["layers"]
    out: list[str] = []
    doubts: list[str] = []
    for row in result["words"]:
        a, b = row["at"], row["end"]
        if row["state"] == "noise":
            continue
        point = "".join(target.before.get(i, "") for i in range(a, a + 1))
        if point and out:
            out[-1] += point.replace("(", "").strip() if "(" not in point else point.split("(")[0]
        if row["from"] == "cmaa62":
            chars = list(target.shown[a:b])
        elif row["from"] == "rule":
            chars = list(target.shown[a][:1].upper() + row["word"][1:] if target.shown[a][:1].isupper() else row["word"])
        else:
            chars = layers[row["from"]].shown(a, b)
            if chars and target.shown[a][:1].isupper() and row["word"][:1] == target.text[a]:
                chars[0] = chars[0].upper()
        if chars and a in target.capital:
            chars[0] = chars[0].upper()
        word = "".join(chars)
        for name in ("bonn20", "mame22", "pustet62", "desclee89", "lasance45"):
            one = layers.get(name)
            if one is not None and one.word(a, b) == row["word"]:
                shown = one.shown(a, b)
                if len(shown) == len(chars):
                    word = "".join(
                        ("J" if c.isupper() else "j") if s in "jJ" and s and c in "iI" and c else c
                        for c, s in zip(chars, shown))
                    break
        else:
            word, unknown = normalise(word)
            doubts += unknown
        if witnesses.bare(word).startswith("alleluia"):
            word = word.replace("j", "i")
        if any(i in target.verse for i in range(a, a + 1)):
            out.append("℣.")
        if a in target.label:
            word = "T. P. " + word
        out.append(("(" if "(" in point else "") + word)
    text = " ".join(out) + target.after
    text = re.sub(r"\s+", " ", text)
    if target.sung:
        text = re.sub(r"^[^℣]{0,40}?(?=℣)", "Alleluia, alleluia. ", text)
    text = re.sub(r"\b([Cc])oel", r"\1ael", text)  # the target's one spelling
    text = re.sub(r"Gloria Patri$", "Gloria Patri.", text)
    text = re.sub(r"\s*[|•■*]\s*", " ", text)
    text = re.sub(r"([,.:;?!]) ?[,.:;]+(?= |$)", r"\1", text)
    return text.strip(), doubts


def collate(root: Path, rows: list[dict]) -> list[dict]:
    """Name, for each page-read text, the layers that carry all its words."""
    streams, words = load_streams(root), lexicon(root)
    known: dict[str, dict] = {}
    for row in rows:
        text = row["text"]
        if text not in known:
            result = resolve(text.replace("(Hic genuflectitur)", ""), streams, words, "")
            slips = {name: [[w["target"], w["readings"][name]] for w in result["words"]
                            if w["state"] not in ("noise", "paschal") and w["readings"][name] in words
                            and received(w["readings"][name]) != received(w["target"])]
                     for name in result["carriers"]}
            known[text] = {"witnesses": [[n, result["layers"][n].page] for n in PUBLIC if n in slips],
                           "slips": slips, "notes": result["notes"]}
        row.update(known[text])
    return rows


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    drafted = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    Path(sys.argv[3]).write_text(json.dumps(collate(Path(sys.argv[1]), drafted), ensure_ascii=False, indent=1), encoding="utf-8")
