"""Cut the 1962 target's text layer into its printed chants.

Every chant of the typical edition stands under one of six headings. A segment
is what the layer holds between a heading and the next printed matter; its
printed Scripture citation is split off, because the citation is the edition's
apparatus and never part of the sung text.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from difflib import SequenceMatcher
import re

ALLELUIA = r"[Aa][lU1I]{1,2}el[uiüú]{1,3}[ij]?a"
ANTIPHON = re.compile(r"\bA[nr][tl](?:iphona|\.)? ?a[dcl] ?([IlOC]\S{5,11})")
OTHER_HEADS = (
    ("Gradual", re.compile(r"^[\W\d]{0,8}(?:\w{1,3} )?Gradua[lt]e\b(?! et)")),
    ("Tract", re.compile(r"^[\W\d]{0,8}(?:\w{1,3} )?Tractus\b")),
    ("Alleluia", re.compile(r"^[\W\d]{0,8}(?:\w{1,3} )?" + ALLELUIA + r"(?:, ?" + ALLELUIA + r")?[.,] ?[VYf]\b")),
)


def heading(line: str) -> tuple[str, int] | None:
    """The slot a line heads, and where the heading ends.

    The recognition damages the antiphon headings freely (`OrTertorium`,
    `adIntroitum`), so the word is matched to the nearest of the three.
    """
    for match in ANTIPHON.finditer(line):
        word = match.group(1)
        for slot, full in (("Introit", "Introitum"), ("Offertory", "Offertorium"), ("Communion", "Communionem")):
            if SequenceMatcher(None, word[: len(full) + 2], full).ratio() > 0.72:
                return slot, match.end()
    for slot, pattern in OTHER_HEADS:
        match = pattern.search(line)
        if match:
            return slot, match.end()
    return None


STOP = re.compile(
    r"^S[ec]{2}r[ec]ta|^Non dicitur|^(?:[\diIl]{1,2}\. ?)?A[nmrU][tlu]\. ?a|Evangelium|Tempore autem|^(?:T |\^ ?)?A Septuagesima|Dicitur Munda|Kyrie, el|^\W?Missa\w* |non dicitur ps|Dicitur G|[Ss]equ.ntia +s|sancti Evangel|^[\W\d]{0,8}(?:\w{1,3} )?(?:Oremus|Oratio|Secret|Post Kyrie|Flectamus|[-—–] ?Levate|Postcommunio|Sequentia\b|Lectio\b|Passio\b|"
    r"Initium\b|Praefatio|Sequ.ntia\b|Continuatio|Quo finito|Feria\b|Dominica\b|DOMINICA|FERIA|Die \d|"
    r"Eodem die|Statio\b|SABBATO|Deinde\b|Post\b.*(?:graduale|tractum)|In Missis votivis|Tempore paschali|"
    r"Et dicuntur|.{0,3}ost Septuag|.?ersu seq|Extra tempus|(?:Pro|In).{1,12} Pontific|Non repetit|Celebrans|Decantat|\d\. Decantat|Absoluta|Hic dicitur|Hie dicitur|Pro\b.*secunda|COMMUNE|IN |MISSA|Missa\b)"
)
# The pilcrow of a rubric is recognised as one of these at a line's start.
RUBRIC = re.compile(r"^(?:[\^¶§•*]{1,2} ?[\[JIft|\]]? ?|T |\^T |f |% |If |4[f\[] |\*[fJ] )(?=[A-Z][a-z])(?!Ps\.? |[A-Z][a-z]+\. \d)")
BOOKS = (
    r"(?:Ps|Isai|Is|Sap|Eccli|Dan|Luc|Matth|Mt|Mr|Marc|Mc|Ioann|Io|Joann|Jo|Act|Rom|Gal|Phil|Apoc|Cant|Tob|Iudith|"
    r"Judith|Exodi|Exod|Ex|Gen|Deut|Hebr|Habac|Philipp|Machab|Colos|Lament|Ierem|Jerem|Ier|Jer|Ioel|Joel|Esth|Num|Zach|Mal|Mich|Hab|Osee|Os|Prov|"
    r"Iob|Job|Baruch|Bar|Thren|Colos|Col|Eph|Ephes|Petri|Petr|Cor|Tim|Thess|Reg|Esdrae|Par|Mach|Agg|Ezech|Tit|Iac|"
    r"Ioannis|Ibid|ibid|Lev|Levit|Iudic)"
)
CITATION = re.compile(
    r"(?<![A-Za-z])(?:[1-4Ii] ?)?" + BOOKS + r"\b(?=\.|[, ]{0,2}\d)\.? ?(?:ibid\.?,?|Ibid\.?,?)?[ ,.;]*"
    r"(?:(?:\d|[iIlnoO](?=[\d ,.\-])|et(?= \d)|cf\.|ac(?= \d)|[-—–,.; ])+)"
)


@dataclass
class Segment:
    slot: str
    page: int  # artifact PDF page
    order: int
    lines: list[tuple[int, int, str]] = field(default_factory=list)  # page, line, text
    heading: str = ""

    @property
    def raw(self) -> str:
        return "\n".join(text for _, _, text in self.lines)


def paschal_second(current: Segment | None, line: str) -> bool:
    """Whether a line goes on with the second verse of a paschal Alleluia.

    In paschal time two verses follow one another, and the Alleluia between
    them can open a line: `Alleluia, alleluia. V. ... / Alleluia. V. ...`.
    """
    if current is None or current.slot != "Alleluia":
        return False
    whole = re.compile(ALLELUIA + r"[,.]? ?" + ALLELUIA)
    return bool(whole.search(current.raw)) and not whole.search(line) and not re.search(
        ALLELUIA + r"\W*$", current.raw)


def segments(pages: list[str]) -> list[Segment]:
    found: list[Segment] = []
    current: Segment | None = None
    for number, page in enumerate(pages, 1):
        if not 80 <= number <= 1075:
            continue
        for index, line in enumerate(page.split("\n")):
            head = heading(line)
            if index == 0 and not head:
                continue  # running head
            line = line.rstrip()
            if not head:  # the paragraph number in the outer margin
                line = re.sub(r"(?<!\d[,;]) +(?:1[5-9]\d|[2-9]\d\d|\d ?\d ?\d ?\d)$", "", line)
            if not line or re.search(r"\d ?[-—–] ?Miss\w* ?Rom", line):
                continue
            if head:
                slot = head[0]
                if slot == "Alleluia" and paschal_second(current, line):
                    current.lines.append((number, index, line))
                    continue
                current = Segment(slot, number, len(found))
                # An antiphon's heading line carries its citation, nothing sung.
                current.heading = line
                current.lines.append((number, index, line if slot == "Alleluia" else ""))
                found.append(current)
                continue
            if current is None:
                continue
            if current.slot == "Introit" and "Patri" not in current.raw and re.fullmatch(r"A\w{1,2}\. ?a\w?\.?", line):
                continue  # the heading recognised a second time, inside its own chant
            if STOP.search(line) or RUBRIC.search(line):
                current = None
                continue
            if len(current.lines) == 1 and current.slot != "Alleluia" and len(
                re.sub(r"[^A-Za-z]", "", CITATION.sub("", line))
            ) < 7 and re.search(r"\d", line):
                current.heading += " " + line  # the citation on a line of its own
                continue
            if len(current.lines) < 90:
                current.lines.append((number, index, line))
    return found
