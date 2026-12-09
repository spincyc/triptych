"""The Code, Canon by Canon: citation lookup, bilingual search, legislative history, and fontes.

Powered directly by the shared DOM-free `code-model.js` and `law-model.js`
through `adapters/law.js`.
"""
from __future__ import annotations

import re
from urllib.parse import parse_qs

from textual import on, work
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.widgets import OptionList, Static
from textual.widgets.option_list import Option

from .. import bridge
from ..dialogs import Ask, Pick, Reading
from ..repo import Refused
from ..surface import Surface
from ..timeline import Doc
from ..widgets import Ink, Panel, ScrollPanel

ADAPTER = "law"
TIGHT = 90
TONE = "$law-color"
KIND_MARKS = {"promulgated": "●", "printed": "○", "unstated": "◌"}
LANG_MODES = ("bilingual", "latin", "english")


def body_text(ink: Doc, body: dict, indent: str) -> None:
    """Present, withheld (with its reason and the establishing act), or unread."""
    state = body["state"]
    if state == "present":
        for line in str(body["text"]).splitlines():
            ink(indent)("┃ ", TONE)(line).line()
        return
    if state == "withheld":
        ink(indent)("⊘ ", "bold $warning")(body["lead"], "bold $warning")(" ".join(body["reason"].split()), "$warning").line()
    else:
        ink(indent)("◌ ", "$text-muted")(body["text"], "italic $text-muted").line()
    if body.get("established"):
        ink(indent)("  ↳ ", TONE).line(body["established"]["sentence"], "italic")


def side_text(ink: Doc, side: dict, indent: str) -> None:
    if side.get("nothing"):
        ink(indent).line(side["nothing"], "italic $text-muted")
        return
    for edition in side.get("editions") or []:
        ink(indent)(edition["label"], "bold")(f"  {edition['language']}", "$text-muted").line()
        body_text(ink, edition["body"], indent + "  ")
    if side.get("body"):
        body_text(ink, side["body"], indent)


def interpretation_text(ink: Doc, card: dict, indent: str) -> None:
    ink(indent)("Force  ", f"bold {TONE}").line(card["force"])
    if card.get("papal"):
        ink(indent)("How the Pope disposed of it  ", f"bold {TONE}").line(card["papal"])
    if card.get("withheld"):
        ink(indent)("⊘ ", "bold $warning").line(" ".join(card["withheld"].split()), "$warning")
    for name in ("question", "answer"):
        if card.get(name):
            ink(indent).line(card[name]["label"], "bold underline")
            ink(indent).line(card[name]["text"])
    for note in card.get("notes") or []:
        ink(indent).line(" ".join(note.split()), "$text-muted")


def stop_text(ink: Doc, stop: dict) -> None:
    indent = "    "
    interpreted = stop["state"] == "interpreted"
    mark = "◆" if interpreted else "●"
    ink(indent[:-2])(f"{mark} ", f"bold {TONE}")(stop["title"], "bold")(f" — {stop['what']}", f"italic {TONE}").line()
    ink(indent).line(stop["meta"], "$text-muted")
    if interpreted:
        ink(indent).line(stop["note"], "italic")
        if stop.get("interpretation"):
            interpretation_text(ink, stop["interpretation"], indent)
    elif stop.get("before") is not None:
        ink(indent).line("Before", "bold")
        side_text(ink, stop["before"], indent + "  ")
        ink(indent).line("After", "bold")
        side_text(ink, stop["after"], indent + "  ")
        ink(indent).line(stop["fields"], "$text-muted")
    elif stop.get("standing") is not None:
        side_text(ink, stop["standing"], indent)
    if stop.get("marker"):
        ink(indent).line(stop["marker"], "$warning")
    for row in stop["basis"]:
        ink(indent)(f"{row['kind']} ", f"bold {TONE}").line(" ".join(row["text"].split()), "$text-muted")


def canon_text(view: dict) -> Doc:
    """Render a canon, its paragraphs, bilingual text, fontes, intra-Code links, and history."""
    ink = Doc()
    ink(view["citation"], f"bold {TONE}")("   " + view["line_label"], "bold")
    if view.get("lang_mode"):
        ink(f"   [{view['lang_mode']}]", "$text-muted")
    ink.line()
    if view["place"]:
        for position, step in enumerate(view["place"]):
            if position:
                ink(" › ", "$text-muted")
            if step["kind"]:
                ink(f"{step['kind']} ", "$text-muted")
            ink(step["label"])
        ink.line()
    else:
        ink.line(view["place_none"], "italic $text-muted")
    ink.line(view["count"], "$text-muted")
    if view.get("standing_summary"):
        ink.line(view["standing_summary"], "$text-muted")
    if view.get("asked_missing"):
        asked_desc = (f"§{view['asked']}" if view.get("asked") else "") + (
            f" {view['asked_item']}°" if view.get("asked_item") else ""
        )
        ink.line(
            f"Notice: {view['citation']} {asked_desc.strip()} is not carried as a distinct paragraph/item; showing all carried paragraphs.",
            "bold $warning",
        )
    for paragraph in view["paragraphs"]:
        ink.line()
        ink(paragraph["citation"], f"bold {TONE}")
        if paragraph.get("asked"):
            ink("  ◀ " + paragraph["asked_mark"], "bold $hotkey")
        ink.line()
        if paragraph.get("error"):
            ink.line(paragraph["error"], "bold $error")
            continue
        ink.line("  " + paragraph["state"], "$text-muted")
        ink.line("  " + paragraph["now_heading"], "bold")
        side_text(ink, paragraph["now"], "    ")
        if paragraph.get("subject_note") or paragraph.get("moved_from") or paragraph.get("replaced_by"):
            if paragraph.get("subject_note"):
                ink.line("  Note: " + paragraph["subject_note"], "italic $warning")
            if paragraph.get("moved_from"):
                ink.line("  Prior numbering: " + paragraph["moved_from"], "$text-muted")
            if paragraph.get("replaced_by"):
                ink.line("  Relocated / succeeded by: " + paragraph["replaced_by"], "$text-muted")
        if paragraph.get("fontes") or paragraph.get("cited_in_fontes"):
            ink.line("  Sourced cross-Code fontes & parallels (press j to jump)", "bold underline")
            for f in paragraph.get("fontes") or []:
                tgt = f.get("target_name") or f.get("target_unit") or f.get("target_citation") or ""
                ink("    [" + f["relation"] + "] ", f"bold {TONE}")(tgt, "bold").line()
                ink.line("      Source: " + f["source"], "$text-muted")
                if f.get("note"):
                    ink.line("      " + f["note"], "italic $text-muted")
            for f in paragraph.get("cited_in_fontes") or []:
                ink("    [referenced as " + f["relation"] + " by] ", f"bold {TONE}")(f.get("name") or f.get("unit") or "", "bold").line()
                ink.line("      Source: " + f["source"], "$text-muted")
        if paragraph.get("cites"):
            ink("  Cites in this Code: ", "bold").line(", ".join(c["name"] for c in paragraph["cites"]), TONE)
        if paragraph.get("cited_by"):
            ink("  Cited by: ", "bold").line(", ".join(c["name"] for c in paragraph["cited_by"]), TONE)
        if paragraph.get("triptych_articles"):
            ink.line("  Discussed in Triptych publications (press j to open)", "bold")
            for art in paragraph["triptych_articles"]:
                ink.line(f"    {art['document']} ({art['provider']})", "$text-muted")
        ink.line("  Through time (press j to open any act)", "bold")
        if paragraph["through_none"]:
            ink.line("    " + paragraph["through_none"], "italic $text-muted")
        for stop in paragraph["through"]:
            stop_text(ink, stop)
    return ink


def act_text(view: dict, *, full: bool) -> Doc:
    """Render an act detail card; avoids empty orphan division headers when truncated."""
    ink = Doc()
    if view.get("missing"):
        return ink.line(view["missing"], "bold $warning")
    ink.line(view["title"], f"bold {TONE}")
    for name, value in view["facts"]:
        ink(f"{name}: ", "bold").line(" ".join(value.split()))
    if view.get("twin"):
        ink("Same instrument on another Code: ", "bold")(
            f"{view['twin']['title']} ({view['twin']['lineLabel']})", TONE
        ).line()
    for comp in view.get("companions") or []:
        ink("Companion parallel act: ", "bold")(f"{comp['title']}", TONE).line()
    if view.get("witnesses"):
        ink.line().line("Attesting witnesses", "bold underline")
        for w in view["witnesses"]:
            ink.line(f"  {w['label']} [{w['rights']}; {w['read_from']}]", "$text-muted")
    if view.get("change_error"):
        ink.line(view["change_error"], "italic $warning")
        return ink
    ink.line().line(view["extent"], "bold")
    if view.get("rests_on"):
        ink.line().line("On what this station rests", "bold underline")
        for title, said in view["rests_on"]:
            ink.line(title, "bold")
            ink.line(" ".join(said.split()), "$text-muted")
    if view.get("divisions"):
        ink.line().line(view["divisions_heading"], "bold underline")
        for row in view["divisions"]:
            ink(f"  {row['title']}", "bold")(f"  {row['meta']}", "$text-muted").line()
            if row["note"]:
                ink.line(f"    {' '.join(row['note'].split())}", "$text-muted")
    if view.get("groups"):
        ink.line().line(view["units_heading"], "bold underline")
        total = 0
        rendered = 0
        for group in view["groups"]:
            canons_list = group["canons"]
            total += len(canons_list)
            if not full and rendered >= 6:
                continue
            ink.line(f"  {group['heading']}", f"bold {TONE}")
            for canon in canons_list:
                if not full and rendered >= 6:
                    break
                rendered += 1
                ink(f"    {canon['citation']}", "bold")(f"  {canon['what']}", f"italic {TONE}").line()
                if canon.get("before") is not None:
                    ink.line("      Before", "$text-muted")
                    side_text(ink, canon["before"], "        ")
                    ink.line("      After", "$text-muted")
                    side_text(ink, canon["after"], "        ")
                elif canon.get("standing") is not None:
                    side_text(ink, canon["standing"], "      ")
                if canon.get("marker"):
                    ink.line(f"      {canon['marker']}", "$warning")
                if full:
                    for row in canon["basis"]:
                        ink(f"      {row['kind']} ", f"bold {TONE}").line(" ".join(row["text"].split()), "$text-muted")
        if not full and total > rendered:
            ink.line(f"  … {total - rendered} more; press enter to read whole or j to jump to a canon", "italic $text-muted")
    if view.get("interpretations"):
        ink.line().line(view["interpretations_heading"], "bold underline")
        ink.line(view["interpretations_note"], "italic $text-muted")
        for row in view["interpretations"]:
            ink.line(f"  {row['citation']}", f"bold {TONE}")
            interpretation_text(ink, row["card"], "    ")
    if view.get("unestablished"):
        ink.line().line("Left unestablished", "bold underline")
        ink.line(view["unestablished_note"], "italic $text-muted")
        for row in view["unestablished"]:
            ink.line(f"  {row['unit']}", "bold").line(f"    {row['marker']}", "$warning")
    if view.get("empty"):
        ink.line(view["empty"], "italic $text-muted")
    if view.get("state_label"):
        ink.line()("  x ", "bold $hotkey").line(view["state_label"], "underline")
    return ink


class Law(Surface):
    key = "8"
    label = "Law"
    HELP = (
        ("g", "exact citation lookup: c. 1095, CIC 1983 c. 750 §2, CIC 1917 c. 1081, CCEO c. 1, D. 1 c. 1, X 1.2.1"),
        ("/", "bilingual full-text search across Latin texts, working English translations, rubrics, and acts"),
        ("j", "jump to any linked canon, act, fontes source, intra-Code citation, Source Library witness, or article"),
        ("L", "cycle text display: Bilingual (Latin + working English) · Official Latin · Working English"),
        ("b", "filter by body of law (Any, Corpus Iuris, 1917, 1983, CCEO)"),
        ("a", "focus the legislative acts list; enter opens one"),
        ("enter", "read the open act whole, or open the highlighted act"),
        ("x", "read the law as it stood after the open act"),
        ("s", "the structure of the Code; s again picks a canon"),
        ("o", "the bodies of law, commonality, and witnesses"),
        ("u", "show shareable /law/#… URL for the open canon or act"),
        ("G", "open a /law/#… URL or hash fragment"),
        ("e", "what this record claims, in its own words"),
        ("backspace", "back to what was open before"),
        ("f", "focus: full width (under 90 columns: swap between lookup/acts and canon)"),
    )
    BINDINGS = [
        Binding("g", "lookup", "exact citation"),
        Binding("slash", "search", "bilingual search"),
        Binding("j", "jump", "jump link"),
        Binding("L", "language", "Latin/English"),
        Binding("b", "body", "body of law"),
        Binding("a", "acts", "acts list"),
        Binding("enter", "open_whole", "read whole", show=False),
        Binding("s", "structure", "structure"),
        Binding("x", "state", "law after act", show=False),
        Binding("o", "bodies", "bodies of law", show=False),
        Binding("u", "share_url", "share URL", show=False),
        Binding("G", "open_url", "open URL", show=False),
        Binding("e", "extent", "extent", show=False),
        Binding("backspace", "back", "back", show=False),
    ]
    DEFAULT_CSS = """
    Law #law-caption { height: auto; padding: 0 1; }
    Law .law-side { width: 52; }
    Law #law-lookup { height: auto; }
    Law #law-acts { height: 1fr; }
    Law #law-canon { width: 1fr; }
    """
    CSS = """
    .law OptionList { scrollbar-color: $law-color 45%; scrollbar-color-hover: $law-color 75%;
        scrollbar-color-active: $law-color; scrollbar-background: $surface; }
    .law.focus .law-side { display: none; }
    .law.narrow .law-side { width: 38; }
    .law.tight .law-side { display: none; }
    .law.tight.focus .law-side { display: block; width: 1fr; }
    .law.tight.focus #law-canon { display: none; }
    """

    def on_resize(self, event) -> None:
        super().on_resize(event)
        self.set_class(event.size.width < TIGHT, "tight")

    def refocus(self) -> None:
        focused = self.app.focused
        if focused is not None and self in focused.ancestors and focused.region.area:
            return
        if self.has_class("tight") and self.has_class("focus"):
            super().refocus()
        else:
            self.query_one("#law-canon", ScrollPanel).focus()

    def _reveal_canon(self) -> None:
        if self.has_class("tight") and self.has_class("focus"):
            self.remove_class("focus")

    def __init__(self, **options) -> None:
        super().__init__(**options)
        self.opening: dict = {}
        self.asked = ""
        self.line = ""
        self.lang_mode = "bilingual"
        self.shown: dict = {}
        self.act: dict = {}
        self.trail: list[tuple[str, dict]] = []
        self.pending: dict = {}

    def build(self) -> None:
        self.mount(
            Static("", id="law-caption"),
            Horizontal(
                Vertical(
                    Panel(Static("", id="law-lookup-text"), title="lookup", id="law-lookup"),
                    Panel(OptionList(id="law-act-list"), title="legislative acts", id="law-acts"),
                    classes="law-side",
                ),
                ScrollPanel(Static("", id="law-canon-text"), title="canon", id="law-canon"),
            ),
        )
        self.start()

    @work(thread=True, exclusive=True, group="law-start")
    def start(self) -> None:
        try:
            opening = bridge.call(ADAPTER, "opening")
        except Refused as refusal:
            self.deliver(self.fail, str(refusal))
            return
        self.deliver(self.opened_with, opening)

    def fail(self, message: str) -> None:
        self.query_one("#law-canon-text", Static).update(Ink()(message, "bold $error").content())

    def opened_with(self, opening: dict) -> None:
        self.opening = opening
        caption = Ink()
        caption("Study aid only — not legal advice. ", "bold $warning")
        if opening.get("recorded_on"):
            caption(f"Record as of {opening['recorded_on']}.", "$warning")
        else:
            caption("No as-of date declared.", "$warning")
        caption.line()
        if opening.get("banner"):
            caption.line(opening["banner"], "bold $error")
        caption(opening["heading"], f"bold {TONE}")("  " + opening["tally"], "$text-muted")
        self.query_one("#law-caption", Static).update(caption.content())
        self._populate_acts()
        self.show_lookup()
        pending, self.pending = self.pending, {}
        if pending:
            self.follow(**pending)
        elif not self.shown:
            self.show_invite()

    def _populate_acts(self) -> None:
        listing = self.query_one("#law-act-list", OptionList)
        listing.clear_options()
        options = []
        for act in self.opening.get("acts", []):
            if self.line and act.get("line") != self.line:
                continue
            ink = Doc()
            mark = "◆" if act.get("act_class") == "interpretation" else KIND_MARKS.get(act["kind"], "●")
            ink(mark + " ", f"bold {TONE}").line(act["title"], "bold")
            ink.line(f"  {act['meta']}", "$text-muted")
            ink(f"  {act['extent']}", f"italic {TONE}")
            options.append(Option(ink, id=f"act-{act['id']}"))
        listing.add_options(options)

    def show_invite(self) -> None:
        ink = Doc()
        ink.line(self.opening["invite"])
        ink.line()
        ink.line(self.opening["rights_heading"], "bold")
        ink.line(self.opening["rights"], "$text-muted")
        ink.line()
        ink.line("Legend", "bold")
        ink("  ┃ ", TONE).line("official Latin statutory text (and project working English translation when toggled)")
        ink("  ⊘ ", "bold $warning").line("withheld third-party text, with stated reason")
        ink("  ◌ ", "$text-muted").line("unread: canon identity carried, Latin text pending ingestion")
        ink("  ◆ ", f"bold {TONE}").line("authentic interpretation (settles meaning without altering wording)")
        ink("  ● ", f"bold {TONE}").line("promulgated act   ○ historical compilation / printed edition")
        self.query_one("#law-canon-text", Static).update(ink.content())
        self.query_one("#law-canon", ScrollPanel).retitle("canon")

    def show_lookup(self) -> None:
        ink = Ink()
        ink("Query   ", "bold")(self.asked or "—", f"bold {TONE}").line()
        label = next((row["label"] for row in self.opening.get("lines", []) if row["id"] == self.line), "Any")
        ink("Body    ", "bold")(label, TONE).line()
        ink("Display ", "bold")(self.lang_mode, "$text-muted").line()
        ink("g cite · / search · j jump · L lang · b body · a acts · s structure", "$text-muted")
        self.query_one("#law-lookup-text", Static).update(ink.content())

    def follow(self, canon: str | None = None, line: str | None = None, act: str | None = None,
               unit: str | None = None, **_) -> None:
        if not self.opening:
            self.pending = {k: v for k, v in dict(canon=canon, line=line, act=act, unit=unit).items() if v}
            return
        if line is not None:
            self.line = self.line_of(line) or ""
            self._populate_acts()
            self.show_lookup()
        if canon:
            self.look_up(canon)
        elif unit:
            self.fetch("unit", unit, self.lang_mode)
        if act:
            self.fetch_act(act, False)

    def look_up(self, text: str) -> None:
        text = text.strip()
        self.asked = text
        self.show_lookup()
        self.fetch("lookup", text, self.line, self.lang_mode)

    def line_of(self, word: str) -> str | None:
        word = word.strip().lower()
        aliases = {
            "1917": "pio-benedictine", "cic17": "pio-benedictine", "pio-benedictine": "pio-benedictine",
            "1983": "johanno-pauline", "cic83": "johanno-pauline", "cic": "johanno-pauline", "johanno-pauline": "johanno-pauline",
            "1990": "orientale", "cceo": "orientale", "orientale": "orientale",
            "ius-antiquum": "ius-antiquum", "corpus": "ius-antiquum",
        }
        if word in aliases:
            return aliases[word]
        for row in self.opening.get("lines", []):
            if word == row["id"].lower():
                return row["id"]
            if re.fullmatch(r"\d{4}", word) and re.search(rf"\b{word}\b", row["label"]):
                return row["id"]
        return None

    def where(self) -> str:
        kind = self.shown.get("view")
        if kind == "canon":
            return f"{self.shown['citation']} · {self.shown['line_label']} · {self.lang_mode}"
        if kind == "act":
            return f"act · {self.act.get('title', '')}"
        if kind == "search":
            return f"search · {self.shown.get('query', '')}"
        if kind in ("structure", "bodies", "extent"):
            return f"law · {kind}"
        return "study aid only — not legal advice"

    # --- Actions ---------------------------------------------------------

    def action_lookup(self) -> None:
        if not self.opening:
            return
        self.app.push_screen(
            Ask(
                "exact citation lookup",
                "e.g. c. 1095, CIC 1983 c. 750 §2, CIC 1917 c. 1081 §1, CCEO c. 1, cc. 1671-1691, D. 1 c. 1, X 1.2.1",
                self.asked,
            ),
            lambda value: value and self.look_up(value),
        )

    def action_search(self) -> None:
        if not self.opening:
            return

        def run_search(value: str | None) -> None:
            if not value or not value.strip():
                return
            self.asked = value.strip()
            self.show_lookup()
            lang_arg = "la" if self.lang_mode == "latin" else ("en" if self.lang_mode == "english" else "all")
            self.fetch("search", value.strip(), self.line, lang_arg)

        self.app.push_screen(
            Ask(
                "bilingual full-text search",
                "Search official Latin texts, working English translations, division rubrics, and acts (diacritics/ligatures folded).",
                self.asked,
            ),
            run_search,
        )

    def action_language(self) -> None:
        idx = LANG_MODES.index(self.lang_mode)
        self.lang_mode = LANG_MODES[(idx + 1) % len(LANG_MODES)]
        self.show_lookup()
        kind = self.shown.get("view")
        if kind == "canon" and self.shown.get("key"):
            self.fetch("canon", self.shown["key"], self.shown.get("asked"), self.lang_mode)
        elif kind == "act" and self.act.get("id"):
            self.fetch_act(self.act["id"], False)
        self.app.refresh_where()

    def action_body(self) -> None:
        if not self.opening:
            return
        offers = [("", "Any body of law")] + [
            (row["id"], f"{row['label']}  ·  {row['acts']} acts · {row.get('canons', 0)} canons")
            for row in self.opening["lines"]
        ]

        def picked(value) -> None:
            if value is None:
                return
            self.line = value
            self._populate_acts()
            self.show_lookup()
            if self.asked:
                if self.shown.get("view") == "search":
                    lang_arg = "la" if self.lang_mode == "latin" else ("en" if self.lang_mode == "english" else "all")
                    self.fetch("search", self.asked, self.line, lang_arg)
                else:
                    self.look_up(self.asked)

        self.app.push_screen(Pick("body of law", offers, "Filter lookup, search, and acts list to one Code."), picked)

    def action_jump(self) -> None:
        links = self.shown.get("links") or (self.act.get("links") if self.shown.get("view") == "act" else None) or []
        if not links:
            self.app.notify("No linked canons, acts, fontes, or publications on the current view.")
            return
        offers = [((lk["kind"], lk["id"]), f"[{lk['kind']}] {lk['label']}" + (f"  ·  {lk['meta']}" if lk.get("meta") else "")) for lk in links]

        def picked(choice) -> None:
            if not choice:
                return
            kind, ident = choice
            if kind == "unit":
                self.fetch("unit", ident, self.lang_mode)
            elif kind == "act":
                self.fetch_act(ident, False)
            elif kind == "source":
                m = re.search(r"edition=([^&]+)", ident)
                if m:
                    self.app.action_surface("sources", edition=m.group(1))
            elif kind == "article":
                m = re.search(r"find=([^&]+)", ident)
                if m:
                    self.app.action_surface("texts", leaf=m.group(1))

        self.app.push_screen(Pick("jump to linked record", offers, "Follow a cross-Code fonte, intra-Code citation, act, witness, or article."), picked)

    def action_share_url(self) -> None:
        kind = self.shown.get("view")
        parts = []
        if kind == "canon":
            if self.shown.get("canon"):
                parts.append(f"canon={self.shown['canon']}")
            if self.shown.get("line"):
                parts.append(f"line={self.shown['line']}")
        elif kind == "act" and self.act.get("id"):
            parts.append(f"act={self.act['id']}")
            if self.act.get("line"):
                parts.append(f"line={self.act['line']}")
        elif kind == "search" and self.shown.get("query"):
            parts.append(f"q={self.shown['query']}")
        if self.lang_mode != "bilingual":
            parts.append(f"lang={self.lang_mode}")
        url = "/law/" + ("#" + "&".join(parts) if parts else "")
        self.app.notify(f"Share URL: {url}")

    def action_open_url(self) -> None:
        def parse_target(raw: str | None) -> None:
            if not raw:
                return
            frag = raw.split("#", 1)[1] if "#" in raw else raw
            qs = parse_qs(frag.lstrip("?#"))
            self.follow(
                canon=(qs.get("canon") or [None])[0],
                line=(qs.get("line") or [None])[0],
                act=(qs.get("act") or qs.get("station") or [None])[0],
                unit=(qs.get("unit") or [None])[0],
            )

        self.app.push_screen(Ask("open /law/#… URL", "Paste a /law/#canon=…&line=… or #act=… URL or hash fragment.", ""), parse_target)

    def action_open_whole(self) -> None:
        if self.shown.get("view") == "act" and self.act:
            self.app.push_screen(
                Reading(f"{self.act.get('title', '')}", act_text(self.act, full=True).content(),
                        "esc close · study aid only — not legal advice", walks=False)
            )

    @work(thread=True, exclusive=True, group="law-canon")
    def fetch(self, fn: str, *args) -> None:
        try:
            view = bridge.call(ADAPTER, fn, *args)
        except Refused as refusal:
            view = {"view": "none", "heading": "", "message": str(refusal)}
        self.deliver(self.show, view)

    def remember(self) -> None:
        if self.shown and self.shown.get("view") != "choices":
            self.trail.append(("shown", self.shown))
            del self.trail[:-12]

    def show(self, view: dict, *, back: bool = False) -> None:
        if not back:
            self.remember()
        self.shown = view
        self._reveal_canon()
        box = self.query_one("#law-canon", ScrollPanel)
        text = self.query_one("#law-canon-text", Static)
        kind = view.get("view")
        if kind == "canon":
            text.update(canon_text(view).content())
            box.retitle(f"{view['citation']} · {view['line_label']}")
            box.border_subtitle = f"{self.lang_mode} · j jump · L lang · u URL · backspace back"
        elif kind == "choices":
            ink = Doc()
            ink.line(view["heading"], f"bold {TONE}")
            ink.line(view["note"]).line()
            for row in view["choices"]:
                ink(f"  {row['citation']}", "bold")(f"  {row['line_label']}", TONE)
                ink(f"  {row['place']}  ·  {row['size']}", "$text-muted").line()
            text.update(ink.content())
            box.retitle(f"{len(view['choices'])} canons match {view['heading']}")
            box.border_subtitle = "choose one in the list"
            offers = [
                ((row["key"], row.get("asked")), f"{row['citation']}  ·  {row['line_label']}  ·  {row['place']}  ·  {row['size']}")
                for row in view["choices"]
            ]
            self.app.push_screen(
                Pick(f"canons matching {view['heading']}", offers, view["note"]),
                lambda pair: pair and self.fetch("canon", pair[0], pair[1], self.lang_mode),
            )
        elif kind == "search":
            ink = Doc()
            total = view["total_canons"] + view["total_acts"] + view["total_divisions"]
            ink.line(f'Search: "{view["query"]}"  ({total} results)', f"bold {TONE}")
            if view["canons"]:
                ink.line().line(f"Canons ({len(view['canons'])} of {view['total_canons']})", "bold underline")
                for h in view["canons"]:
                    ink(f"  {h['name']}", "bold")(f"  {h['line_label']}", TONE)(f"  [{', '.join(h['matchedIn'])}]", "$text-muted").line()
                    if h.get("snippet"):
                        ink.line(f"    {h['snippet']}", "$text-muted")
            if view["acts"]:
                ink.line().line(f"Acts ({len(view['acts'])} of {view['total_acts']})", "bold underline")
                for a in view["acts"]:
                    ink(f"  {a['date']}  {a['title']}", "bold")(f"  {a['line_label']}", TONE).line()
            if view["divisions"]:
                ink.line().line(f"Divisions ({len(view['divisions'])})", "bold underline")
                for dv in view["divisions"]:
                    ink.line(f"  {dv.get('designation', '')} {dv.get('title', '')}".strip(), "bold")
            if not total:
                ink.line().line("No canons, rubrics, or acts matched this search.", "italic $text-muted")
            text.update(ink.content())
            box.retitle(f"search · {view['query']}")
            box.border_subtitle = "j jump to any hit · / new search · backspace back"
        elif kind == "structure":
            text.update(self.structure_text(view).content())
            box.retitle("the structure of the Code")
            box.border_subtitle = "s again: open a canon from it"
        elif kind == "bodies":
            text.update(self.bodies_text(view).content())
            box.retitle("bodies of law, commonality, and witnesses")
            box.border_subtitle = "j jump to shared act or witness · backspace back"
        elif kind == "extent":
            ink = Doc()
            ink.line(view["text"])
            text.update(ink.content())
            box.retitle("what this record claims")
            box.border_subtitle = "backspace back"
        elif kind == "act":
            self.act = view["act"]
            text.update(act_text(view["act"], full=False).content())
            box.retitle(f"act · {view['act'].get('act_class') or view['act'].get('kind', '')}")
            box.border_subtitle = "enter read whole · j jump · x law after act · backspace back"
        else:
            ink = Doc()
            if view.get("heading"):
                ink.line(view["heading"], f"bold {TONE}")
            ink.line(view.get("message", ""), "italic")
            text.update(ink.content())
            box.retitle("canon")
            box.border_subtitle = ""
        box.scroll_home(animate=False)
        self.app.refresh_where()

    def action_back(self) -> None:
        while self.trail:
            _, view = self.trail.pop()
            if view.get("view") != "choices":
                self.show(view, back=True)
                return

    def action_acts(self) -> None:
        if self.has_class("tight") and not self.has_class("focus"):
            self.add_class("focus")
        self.query_one("#law-act-list", OptionList).focus()

    @on(OptionList.OptionSelected, "#law-act-list")
    def picked_act(self, event: OptionList.OptionSelected) -> None:
        if event.option.id and event.option.id.startswith("act-"):
            ident = event.option.id[4:]
            self.fetch_act(ident, self.act.get("id") == ident and self.shown.get("view") == "act")

    @work(thread=True, exclusive=True, group="law-act")
    def fetch_act(self, ident: str, read: bool) -> None:
        try:
            view = bridge.call(ADAPTER, "act", ident, self.lang_mode)
        except Refused as refusal:
            view = {"missing": str(refusal)}
        self.deliver(self.show_act, view, read)

    def show_act(self, view: dict, read: bool) -> None:
        self.act = view
        if read:
            self.app.push_screen(
                Reading(f"{view.get('title', '')}", act_text(view, full=True).content(),
                        "esc close · study aid only — not legal advice", walks=False)
            )
            return
        self.show({"view": "act", "act": view})

    def action_state(self) -> None:
        if self.shown.get("view") != "act" or not self.act.get("state_label"):
            self.app.notify("Open an act first (a, then enter) to inspect the law as it stood after it.")
            return
        self.fetch_state(self.act["id"])

    @work(thread=True, exclusive=True, group="law-state")
    def fetch_state(self, ident: str) -> None:
        try:
            view = bridge.call(ADAPTER, "state", ident)
        except Refused as refusal:
            view = {"error": str(refusal)}
        self.deliver(self.read_state, view)

    def read_state(self, view: dict) -> None:
        ink = Doc()
        if view.get("error"):
            ink.line(view["error"], "bold $error")
        else:
            ink.line(view["summary"], "bold")
            for division in view["divisions"]:
                ink.line().line(division["title"], f"bold {TONE}")
                if division["designation"]:
                    ink.line(division["designation"], "$text-muted")
                for unit in division["units"]:
                    ink.line(f"  {unit['citation']}", "bold")
                    side_text(ink, unit["side"], "    ")
            if view["unestablished"]:
                ink.line().line("Not established at this point", "bold underline")
                for marker in view["unestablished"]:
                    ink.line(f"  {marker}", "$warning")
            if view["interpretations"]:
                ink.line().line("Interpretations standing at this point", "bold underline")
                for row in view["interpretations"]:
                    ink.line(f"  {row['citation']}", "bold").line(f"    {row['record']}", "$text-muted")
        self.app.push_screen(Reading("Law as it stood after this act", ink.content(), view.get("title", ""), walks=False))

    def action_structure(self) -> None:
        if not self.opening:
            return
        if self.shown.get("view") == "structure":
            self.show_structure_pick(self.shown)
        else:
            self.fetch("structure")

    def structure_text(self, view: dict) -> Doc:
        ink = Doc()
        ink.line("Books, Parts, Titles, and Chapters in canonical order, with official Latin rubrics.", "italic $text-muted")

        def walk(node: dict, depth: int) -> None:
            pad = "  " * depth
            if node.get("unplaced"):
                ink(pad + node["unplaced"], "italic")(", ".join(row["citation"] for row in node["canons"])).line()
                return
            ink(pad)(f"{node['kind']} ", "$text-muted")(node["label"], "bold")(f"  {node['count']}", TONE).line()
            for child in node["children"]:
                walk(child, depth + 1)
            if node["canons"]:
                ink(pad + "  ")
                for position, canon in enumerate(node["canons"]):
                    if position:
                        ink(" · ", "$text-muted")
                    ink(canon["citation"])
                    if canon["size"]:
                        ink(f" {canon['size']}", "$text-muted")
                    if canon["gone"]:
                        ink(f" ({canon['gone']})", "italic $text-muted")
                ink.line()

        for body in view["bodies"]:
            ink.line()
            if body["label"]:
                ink.line(body["label"], f"bold {TONE}")
            if body["none"]:
                ink.line(body["none"], "italic $text-muted")
            for node in body["tree"]:
                walk(node, 0)
        return ink

    def show_structure_pick(self, view: dict) -> None:
        offers: list[tuple[str, str]] = []

        def walk(node: dict, trail: list[str], body: str) -> None:
            if node.get("unplaced"):
                for canon in node["canons"]:
                    offers.append((canon["key"], f"{canon['citation']}  ·  {body}  ·  unplaced"))
                return
            here = trail + [f"{node['kind']} {node['label']}".strip()]
            for canon in node["canons"]:
                offers.append((canon["key"], f"{canon['citation']}  ·  {body}  ·  {' › '.join(here)}"))
            for child in node["children"]:
                walk(child, here, body)

        for body in view["bodies"]:
            for node in body["tree"]:
                walk(node, [], body["label"])
        self.app.push_screen(
            Pick("open a canon from structure", offers, "Canonical division tree."),
            lambda value: value and self.fetch("canon", value, None, self.lang_mode),
        )

    def action_bodies(self) -> None:
        if self.opening:
            self.fetch("bodies")

    def bodies_text(self, view: dict) -> Doc:
        ink = Doc()
        ink.line(
            "Each Code numbers independently. Sourced cross-Code parallels appear in each canon's fontes panel; press j to jump to a shared base act or witness.",
            "italic $text-muted",
        )
        for line in view["lines"]:
            ink.line().line(line["heading"], f"bold {TONE}")
            ink.line(line["meta"], "$text-muted")
            if line["note"]:
                ink.line(" ".join(line["note"].split()))
        ink.line()
        for pair in view["pairs"]:
            ink.line(pair["heading"], "bold")
            ink.line(pair["text"], "$text-muted")
        if view.get("witnesses"):
            ink.line().line(f"Registered witnesses ({len(view['witnesses'])})", "bold underline")
            for w in view["witnesses"]:
                ink.line(f"  {w['label']} ({w['printed']}, {w['language']}, {w['rights']})", "$text-muted")
        return ink

    def action_extent(self) -> None:
        if self.opening:
            self.show({"view": "extent", "text": self.opening.get("extent") or "This record states no extent."})

    @on(OptionList.OptionHighlighted, "#law-act-list")
    def highlighted_act(self, event: OptionList.OptionHighlighted) -> None:
        box = self.query_one("#law-acts", Panel)
        box.border_subtitle = "enter open · again to read whole"
