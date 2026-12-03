"""Extract Swete’s Greek reading tables from the retained First1KGreek TEI."""

from __future__ import annotations

import xml.etree.ElementTree as ET


_NAMESPACE = "{http://www.tei-c.org/ns/1.0}"
_ENOCH = "urn:cts:greekLit:tlg1463.tlg001.1st1K-grc1"
_DANIEL_OG = "urn:cts:greekLit:tlg0527.tlg056.1st1K-grc1"
_ECCLESIASTES = "urn:cts:greekLit:tlg0527.tlg030.opp-grc2"
_BLOCKS = {"p", "l", "lg", "head"}


def _edition(xml_bytes: bytes) -> ET.Element:
    document = ET.fromstring(xml_bytes)
    for element in document.iter():
        element.tag = element.tag.removeprefix(_NAMESPACE)
    edition = document.find("./text/body/div[@type='edition']")
    if edition is None:
        raise ValueError("The TEI has no edition division.")
    return edition


def _inline(element: ET.Element) -> str:
    if element.tag in {"note", "pb", "milestone"}:
        return ""
    if element.tag == "lb":
        return "" if element.get("break") == "no" else " "
    if element.tag == "gap":
        return " […] "
    pieces = [element.text or ""]
    for child in element:
        separator = " " if child.tag in _BLOCKS else ""
        pieces.extend((separator, _inline(child), separator, child.tail or ""))
    return "".join(pieces)


def _printed_boundaries(edition: ET.Element) -> None:
    """Restore page-verified printed boundaries missed by the digital segmentation."""
    if edition.get("n") == _ENOCH:
        # Vol. III, p. 809. An unassigned Syncellus fragment follows 89:49.
        last = edition.find("./div[@subtype='chapter'][@n='89']")
        if last is None:
            raise ValueError("Missing Enoch 89 before the fragment of uncertain chapter.")
        rubric = next((node for node in last.findall("note") if node.text == "Cap. incert."), None)
        if rubric is None:
            raise ValueError("Missing Enoch fragment rubric.")
        fragment = ET.SubElement(edition, "div", subtype="chapter", n=rubric.text)
        for node in list(last)[list(last).index(rubric):]:
            last.remove(node)
            fragment.append(node)
        if [node.get("n") for node in fragment.findall("div")] != ["1", "2", "3", "4", "5"]:
            raise ValueError("Unexpected Enoch fragment boundaries.")
    elif edition.get("n") == _DANIEL_OG:
        # Vol. III, p. 534. The second paragraph belongs to the unnumbered
        # opening of chapter V and precedes the separately printed verse 1.
        prior = edition.find("./div[@n='4']/div[@n='34c']/p")
        following = edition.find("./div[@n='5']")
        if prior is None or following is None:
            raise ValueError("Missing Old Greek Daniel IV–V boundary.")
        rubric = prior.find("note[@type='marginal']")
        paragraph = prior.find("lg")
        if rubric is None or rubric.text != "V" or paragraph is None:
            raise ValueError("Missing Old Greek Daniel chapter V rubric or opening.")
        # The marginal V stands after the opening line, at the right of the
        # page. The encoder left that line in the preceding paragraph's text.
        preceding, mark, opening = (prior.text or "").rpartition("\nΒαλτασὰρ")
        if not mark or not opening.startswith(" ὸ βασιλεὺς ἐποίησεν δοχὴν"):
            raise ValueError("Unexpected opening of Old Greek Daniel V.")
        prior.text = preceding
        paragraph.text = mark.lstrip() + opening + " " + (paragraph.text or "")
        prior.remove(paragraph)
        following.insert(0, paragraph)
    elif edition.get("n") == _ECCLESIASTES:
        # Vol. II, p. 480. The visible inline numeral precedes ἐκεῖ.
        prior = edition.find("./div[@n='1']/div[@n='5']/l[last()]")
        following = edition.find("./div[@n='1']/div[@n='6']/l")
        if prior is None or following is None:
            raise ValueError("Missing Ecclesiastes 1:5–6.")
        prior_text, marker, next_text = (prior.text or "").partition("6ἐκεῖ")
        if not marker:
            raise ValueError("Missing inline Ecclesiastes 1:6 boundary.")
        prior.text = prior_text
        following.text = "ἐκεῖ" + next_text + " " + (following.text or "")
        # Pp. 496 and 498 print (1) before the following separate verse 1.
        for chapter in ("8", "9"):
            group = edition.find(f"./div[@n='{chapter}']/lg")
            first_line = None if group is None else group.find("l")
            if first_line is None or not (first_line.text or "").startswith("(1)"):
                raise ValueError(f"Missing parenthetical Ecclesiastes {chapter}:(1).")
            first_line.text = first_line.text.removeprefix("(1)")
            group.tag = "div"
            group.set("subtype", "verse")
            group.set("n", "(1)")


def reader_tsv(xml_bytes: bytes) -> bytes:
    """Return ordered, native-addressed lines, including unnumbered and empty units."""
    edition = _edition(xml_bytes)
    _printed_boundaries(edition)
    rows = ["ordinal\tchapter\tverse\ttext"]

    def emit(chapter: str, verse: str, text: str) -> None:
        rows.append("\t".join((str(len(rows)), chapter, verse, text)))

    def visit(element: ET.Element, chapter: str = "", verse: str = "") -> None:
        is_verse = element.get("subtype") == "verse"
        if element.get("subtype") == "chapter":
            chapter = element.attrib["n"]
        if is_verse:
            verse = element.attrib["n"]
        parts = [element.text or ""]
        emitted = False

        def flush() -> None:
            nonlocal emitted
            text = " ".join("".join(parts).split())
            if text or (is_verse and not emitted):
                emit(chapter, verse, text)
                emitted = True
            parts.clear()

        for child in element:
            if child.tag == "div":
                flush()
                visit(child, chapter, verse)
            elif not verse and child.tag in _BLOCKS:
                flush()
                text = " ".join(_inline(child).split())
                if text:
                    emit(chapter, "", text)
            else:
                separator = " " if child.tag in _BLOCKS else ""
                parts.extend((separator, _inline(child), separator))
            parts.append(child.tail or "")
        flush()

    visit(edition)
    return ("\n".join(rows) + "\n").encode("utf-8")


def enoch_notes_tsv(xml_bytes: bytes) -> bytes:
    """Retain the page-foot parallels and apparatus without assigning verse addresses."""
    edition = _edition(xml_bytes)
    if edition.get("n") != _ENOCH:
        raise ValueError("The Enoch page notes require the Swete Enoch TEI.")
    rows = ["note_ordinal\tpreceding_tei_page_marker\ttext"]
    page = ""

    def visit(element: ET.Element) -> None:
        nonlocal page
        if element.tag == "pb":
            page = element.get("n", "")
        elif element.tag == "note" and element.get("type") == "footnote":
            rows.append("\t".join((str(len(rows)), page, " ".join("".join(element.itertext()).split()))))
            return
        for child in element:
            visit(child)

    visit(edition)
    return ("\n".join(rows) + "\n").encode("utf-8")
