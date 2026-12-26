"""Read the Missal witnesses' text layers for the sung-proper collation.

The witnesses are the ones `src/sources/works/catholic-church/missale-romanum/`
already registers. Most of them are not tracked here, so each is fetched again
from its recorded `source_url` into a scratch directory and its SHA-256 is
checked before a byte is read:

  cmaa62    the 1962 typical edition, CMAA facsimile PDF: THE TARGET
  mame22    Tours Mame 1922, public domain, Internet Archive text layer
  benz62    Benziger 1962 *iuxta typicam*, text layer: a second recognition of
            the target's wording, used to find recognition damage and never as
            a publication witness
  bonn20    the 2004 Bonn re-setting of the 1920 text: typed, so free of
            recognition damage, but a modern setting whose rights are
            unresolved. A control on damaged letters only; never a witness
  desclee89 Tournai Desclee 1889, public domain, tracked text layer
  lasance45 Lasance and Walsh 1945, public domain in the United States by
            failure to renew, tracked text layer: its Latin columns are the
            only registered public-domain witness for Masses of 1925-1945
  pustet62  Ratisbon Pustet 1862, public domain, tracked text layer

A text layer never supplies a reading on its own. See `chant_collation.py`.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import unicodedata

REPO = Path(__file__).resolve().parents[2]
EDITIONS = REPO / "src/sources/works/catholic-church/missale-romanum/editions"
SHA = {
    "cmaa62": "648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a",
    "mame22": "e30d731cefbc25b1c806e49365c9cdb0fc54ad4a36ee08e7d544f2f024bbc9f6",
    "mame22xml": "051c6c0fc596bae2732161e243a501421045f232d52fbd33dc92f700ff1f3c3e",
    "mame22pdf": "9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005",
    "bonn20": "b676ce5c9598b434ac6b356dd48a49c7e864deb49a45480db1f2a5068738ca1d",
    "benz62": "2a2da44d4f2054ffd9fa5a0fa87ec427fe2a99410f438112282eed82254585ce",
    "desclee89": "715f57fd58abd4e3ca46794e137cf1fa703d5da5250f1842767da73ecc6b1692",
    "pustet62": "f34bc7cf9293ffb353159e94118f4316bb4cc0a60230b315904dc77ba2502162",
    "lasance45": "80b34759fb18ec60f6205460c2ac24dc9e4a861938a94ef1f8e04a08a398ac9a",
}
FILES = {
    "cmaa62": "cmaa62/missale62.pdf",
    "mame22": "mame22txt/mame22_djvu.txt",
    "mame22xml": "mame22xml/mame22_djvu.xml",
    "mame22pdf": "mame22/mame22.pdf",
    "bonn20": "bonn1920/bonn1920.pdf",
    "benz62": "benz62/benz62_djvu.txt",
}
TRACKED = {
    "desclee89": EDITIONS / "1889-tournai-desclee-leo-xiii-recognitum/artifacts/"
    "ia-djvu-ocr-715f57fd/missaleromanumex1889cath_djvu.txt",
    "pustet62": EDITIONS / "pustet-ratisbon-1862/artifacts/"
    "missale-romanum-1862-text-f34bc7cf/missale-romanum-1862-text.txt",
    "lasance45": REPO / "src/sources/works/francis-xavier-lasance/the-new-roman-missal/editions/"
    "benziger-revised-1945/artifacts/new-roman-missal-text-80b34759/new-roman-missal-text.txt",
}
# Leaves bound into the scanned Desclee volume after 1889, by text-layer line.
# Each ends in its own later imprimatur (1891 to 1928), so a match inside one
# is not a reading of the 1889 book and is never counted as one.
DESCLEE_LATER_LEAVES = (
    (16000, 16185), (40700, 40995), (54600, 54825), (55100, 55355), (63600, 63850), (75340, 75512), (76700, 77088),
)


def witness_path(root: Path, name: str) -> Path:
    path = TRACKED.get(name) or root / FILES[name]
    digest = sha256(path.read_bytes()).hexdigest()
    if digest != SHA[name]:
        raise SystemExit(f"{name}: {path} hashes {digest}, not the registered {SHA[name]}")
    return path


def bare(text: str) -> str:
    """Letters only, in the forms the 2026-09-03 rule calls one word.

    Accents, ligatures, consonantal i/j, case, pointing and spaces are the
    declared transformations; everything else is kept, so two bare strings are
    equal only where the letters of every word are.
    """
    text = text.replace("æ", "ae").replace("Æ", "ae").replace("œ", "oe").replace("Œ", "oe")
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z]", "", text.replace("j", "i"))


@dataclass
class Stream:
    """One witness as a letter string, each letter keeping its place."""

    name: str
    letters: str
    place: list  # per letter: (page or line number, line index, column)
    lines: list[str]
    seeds: dict[str, list[int]] = field(default_factory=dict)

    def index(self, size: int = 9) -> None:
        seeds: dict[str, list[int]] = {}
        for i in range(0, len(self.letters) - size + 1):
            seeds.setdefault(self.letters[i:i + size], []).append(i)
        self.seeds = seeds


def pages_of(root: Path) -> list[str]:
    """The target's text layer, one string per PDF page, in reading order."""
    path = witness_path(root, "cmaa62")
    cached = path.with_suffix(".raw.txt")
    if not cached.is_file():
        subprocess.run(["pdftotext", "-raw", str(path), str(cached)], check=True)
    return cached.read_text(encoding="utf-8").split("\f")


def _fold(char: str) -> str:
    return bare(char)


def stream_of(name: str, lines: list[str], pages: list[int] | None = None) -> Stream:
    letters: list[str] = []
    place: list = []
    for number, line in enumerate(lines):
        for column, char in enumerate(line):
            for one in _fold(char):
                letters.append(one)
                place.append((pages[number] if pages else number + 1, number, column))
    return Stream(name, "".join(letters), place, lines)


MAME_PAGE = re.compile(r"<OBJECT ")


def mame_lines(root: Path) -> tuple[list[str], list[int]]:
    """Mame's lines with PDF page numbers, from the DjVu XML's own page objects.

    The XML and the plain text layer are one recognition; the XML alone says
    which page a line stands on.
    """
    import html

    path = witness_path(root, "mame22xml")
    lines: list[str] = []
    pages: list[int] = []
    page = 0
    words: list[str] = []
    for raw in path.open(encoding="utf-8"):
        if "<OBJECT " in raw:
            page += 1
        elif "<LINE" in raw:
            words = []
        elif "<WORD" in raw:
            words += [html.unescape(m) for m in re.findall(r">([^<]*)</WORD>", raw)]
        if "</LINE>" in raw:
            lines.append(" ".join(words))
            pages.append(page)
            words = []
    return lines, pages


def bonn_text(root: Path) -> str:
    path = witness_path(root, "bonn20")
    cached = path.with_suffix(".raw.txt")
    if not cached.is_file():
        subprocess.run(["pdftotext", "-raw", str(path), str(cached)], check=True)
    return cached.read_text(encoding="utf-8")


def bonn_stream(root: Path, strip) -> Stream:
    lines: list[str] = []
    pages: list[int] = []
    for number, page in enumerate(bonn_text(root).split("\f"), 1):
        for line in page.split("\n"):
            lines.append(line)
            pages.append(number)
    text = strip("\n".join(re.sub(r"[-¬]$", "", one) for one in lines)).split("\n")
    stream = stream_of("bonn20", text, pages)
    stream.lines = lines
    return stream
