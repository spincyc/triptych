"""Progressive publication navigation around immutable, source-owned bodies.

The caller supplies admitted outputs and their declared source owners. This
module never discovers publications, grants admission, or rewrites body HTML.
"""
from __future__ import annotations

from html import escape
from html.parser import HTMLParser
import json
import posixpath
import re
from urllib.parse import quote

import _site_chrome
import _site_languages


SEASONAL_ORDER_1962 = (
    "advent",
    "christmas",
    "epiphany",
    "time-after-epiphany",
    "septuagesima",
    "lent",
    "passiontide",
    "easter",
    "ascensiontide",
    "octave-of-pentecost",
    "time-after-pentecost",
)
SEASONAL_ORDER_POSTCONCILIAR = (
    "advent",
    "christmas",
    "christmas-time",
    "ordinary-time",
    "lent",
    "sacred-paschal-triduum",
    "easter-time",
)
SERVER_GUIDE_KINDS = frozenset({
    "server-low-mass",
    "server-trainer",
    "server-sung",
    "server-cards",
    "server-postconciliar-simple",
    "server-postconciliar-trainer",
    "server-postconciliar-sung",
    "server-postconciliar-cards",
})
SERVER_GUIDE_ORDER = (
    "01-low-mass",
    "01-low-mass-trainer-manual",
    "01-low-mass-flash-cards",
    "02-missa-cantata",
    "02-missa-cantata-cue-cards",
    "03-solemn-mass",
    "03-solemn-mass-cue-cards",
    "01-simple-mass",
    "01-simple-mass-trainer-manual",
    "01-simple-mass-flash-cards",
    "02-sung-parish-mass",
    "02-sung-parish-mass-cue-cards",
    "03-solemn-mass-with-deacon",
    "03-solemn-mass-with-deacon-cue-cards",
)
PICTORIAL_DICTIONARY_KINDS = frozenset({
    "pictorial-dictionary",
    "pictorial-dictionary-postconciliar",
})
PICTORIAL_DICTIONARY_ORDER = (
    "comprehensive",
    "altar-server",
    "sacristan",
    "mc-trainer",
    "general-reader",
    "pontifical-ceremonies",
)
CORE_REFERENCE_KINDS = {
    "mass-ordinary": 0,
    "assembly-reference": 1,
    "calendar-reference": 2,
}
LONG_TOC_THRESHOLD = 40
# The reader's own words in the default language. Every language's words are
# `reader_*` and `treatment_*` in release/site-languages.toml; these are the
# English table's values, kept here so an English reader needs no lookup, and
# tools/tests/test_site_languages.py holds the two equal.
ENGLISH = {
    "treatment_synthesis": "Synthesis",
    "treatment_homily": "Homily",
    "treatment_full_study_guide": "Full Study Guide",
    "treatment_full_text": "Full Text",
    "reader_previous": "Previous",
    "reader_next": "Next",
    "reader_previous_celebration": "Previous celebration",
    "reader_next_celebration": "Next celebration",
    "reader_previous_document": "Previous document",
    "reader_next_document": "Next document",
    "reader_select_celebration": "Sunday / celebration",
    "reader_select_document": "Document",
    "reader_copy_section_link": "Copy section link",
    "reader_progress": "Reading progress",
    "reader_contents": "Contents",
    "reader_document_sections": "Document sections",
    "reader_treatments": "Treatments",
    "reader_subsections_of": "Subsections of {label}",
    "reader_document": "Document",
    "reader_unavailable": "That document is unavailable. Choose another document.",
    "reader_section_link": "Section link",
    "reader_select_and_copy": "Select and copy the section link.",
    "reader_section_link_copied": "Section link copied.",
}
# The strings publication-reader.js shows, under the names it reads them by
# from `data-reader-strings` (a non-default language's reader only).
SCRIPT_STRINGS = {
    "unavailable": "reader_unavailable",
    "sectionLink": "reader_section_link",
    "selectAndCopy": "reader_select_and_copy",
    "copied": "reader_section_link_copied",
}


def language_strings(leaf: str) -> dict | None:
    """The reader strings of a leaf's language, or None for the default language."""
    tag = _site_languages.publication_language(leaf)
    if tag == _site_languages.default_language().tag:
        return None
    return _site_chrome.strings(tag)


def treatment_label(role: str, kind: str, strings: dict | None = None) -> str:
    words = strings or ENGLISH
    if role == "synthesis":
        return words["treatment_synthesis"]
    if role == "homily":
        return words["treatment_homily"]
    if role == "canonical":
        return words["treatment_full_study_guide"] if kind.startswith("proper-") else words["treatment_full_text"]
    return role.replace("-", " ").replace("_", " ").title()


def _browse_collection(provider: str, owner: str, kind: str) -> tuple[str, str, str, str]:
    leaf = owner.removeprefix(provider + "/")
    language = _site_languages.publication_language(leaf)
    base = _site_languages.collection_identity(leaf)
    parent = posixpath.dirname(owner)
    if kind in SERVER_GUIDE_KINDS:
        return (provider, language, parent, "altar-server-guides")
    if kind in CORE_REFERENCE_KINDS:
        if base.startswith("liturgy/roman-rite/1962/"):
            rite_root = provider + "/liturgy/roman-rite/1962"
        elif base.startswith("liturgy/roman-rite/postconciliar/"):
            rite_root = provider + "/liturgy/roman-rite/postconciliar"
        elif posixpath.basename(parent) in {"ordinary", "reference"}:
            rite_root = posixpath.dirname(parent)
        else:
            rite_root = parent
        return (provider, language, rite_root, "liturgy-core-reference")
    return (provider, language, parent, kind)


def _rank_key(slug: str, order: tuple[str, ...], owner: str) -> tuple[int, str, str]:
    try:
        position = order.index(slug)
    except ValueError:
        position = len(order)
    return (position, slug, owner)


def _browse_sort_key(group: dict) -> tuple:
    kind = group["kind"]
    owner = group["owner"]
    slug = posixpath.basename(owner)
    if kind == "seasonal-handbook-1962":
        return _rank_key(slug, SEASONAL_ORDER_1962, owner)
    if kind == "seasonal-handbook-postconciliar":
        return _rank_key(slug, SEASONAL_ORDER_POSTCONCILIAR, owner)
    if kind in SERVER_GUIDE_KINDS:
        return _rank_key(slug, SERVER_GUIDE_ORDER, owner)
    if kind in PICTORIAL_DICTIONARY_KINDS:
        return _rank_key(slug, PICTORIAL_DICTIONARY_ORDER, owner)
    if kind in CORE_REFERENCE_KINDS:
        return (CORE_REFERENCE_KINDS[kind], slug, owner)
    return (0, owner, owner)


def _shared_colon_prefix(titles: list[str], minimum: int = 20) -> str:
    """Return the longest shared leading `Prefix: ` (len >= minimum) across all titles."""
    if len(titles) <= 1:
        return ""
    first = titles[0]
    best = ""
    start = 0
    while True:
        found = first.find(": ", start)
        if found < 0:
            break
        candidate = first[: found + 2]
        if len(candidate) >= minimum and all(
            title.startswith(candidate) and title[len(candidate):].strip()
            for title in titles
        ):
            best = candidate
        start = found + 2
    return best


def contexts(records: dict, admitted: set, products: dict, routes: set) -> dict:
    """Derive browse groups from provider, source parent and declared kind.

    Treatment identity comes from the output role within its source owner;
    filenames and similar titles never establish a companion relationship.
    """
    groups = {}
    for key, (record, output) in sorted(records.items()):
        if key not in admitted:
            continue
        provider, leaf = key
        reader = f"web/{provider}/{leaf}.html"
        printer = f"print/{provider}/{leaf}.html"
        target = reader if reader in routes else printer if printer in routes else None
        if target is None:
            continue
        owner = record["id"]
        group = groups.setdefault(owner, {
            "owner": owner, "provider": provider, "kind": record["kind"],
            "collection": _browse_collection(provider, owner, record["kind"]),
            "outputs": [],
        })
        product = products.get(f"publication:{provider}/{leaf}", {})
        group["outputs"].append({
            "key": key, "role": output["role"], "href": target,
            "label": treatment_label(output["role"], record["kind"], language_strings(leaf)),
            "title": product.get("title") or leaf.rsplit("/", 1)[-1].replace("-", " ").title(),
        })
    priority = {"canonical": 0, "synthesis": 1, "homily": 2}
    for group in groups.values():
        group["outputs"].sort(key=lambda row: (priority.get(row["role"], 3), row["role"], row["key"]))
        group["title"] = group["outputs"][0]["title"]
    result = {}
    for group in groups.values():
        siblings = sorted((candidate for candidate in groups.values()
                           if candidate["collection"] == group["collection"]), key=_browse_sort_key)
        for output in group["outputs"]:
            choices = []
            for sibling in siblings:
                selected = next((row for row in sibling["outputs"] if row["role"] == output["role"]), None)
                fallback = selected is None
                selected = selected or sibling["outputs"][0]
                choices.append({"owner": sibling["owner"], "href": selected["href"],
                                "title": sibling["title"], "fallback": fallback,
                                "label": selected["label"]})
            result[output["key"]] = {**group, "current": output, "choices": choices}
    return result


class _Sections(HTMLParser):
    """Read real section anchors without mutating sealed print-part DOM."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self, content):
        super().__init__(convert_charrefs=True)
        self.stack, self.sections, self.active, self.seen, self.ids = [], [], None, set(), set()
        self.feed(content)
        self.close()

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in {"h2", "h3", "h4"}:
            target = attrs.get("id") or next((row[1] for row in reversed(self.stack) if row[1]), None)
            self.active = {"tag": tag, "id": target, "text": []}
        if tag not in self.VOID:
            self.stack.append((tag, attrs.get("id")))

    def handle_data(self, data):
        if self.active is not None:
            self.active["text"].append(data)

    def handle_endtag(self, tag):
        if self.active and tag == self.active["tag"]:
            item = self.active
            label = re.sub(r"\s+", " ", "".join(item["text"])).strip()
            if item["id"] and label and item["id"] not in self.seen:
                self.sections.append((int(tag[1]), item["id"], label))
                self.seen.add(item["id"])
            self.active = None
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break


def _render_toc_items(sections: list[tuple[int, str, str]], words: dict = ENGLISH) -> str:
    def item_link(identifier: str, label: str) -> str:
        return '<a data-reader-section href="#' + escape(quote(identifier, safe=''), quote=True) + '">' + escape(label) + '</a>'

    def flat_item(level: int, identifier: str, label: str) -> str:
        return '<li class="publication-reader__section-level-' + str(level) + '">' + item_link(identifier, label) + '</li>'

    has_grouped_children = False
    if len(sections) >= LONG_TOC_THRESHOLD:
        seen_h2 = False
        for level, _, _ in sections:
            if level == 2:
                seen_h2 = True
            elif seen_h2 and level > 2:
                has_grouped_children = True
                break
    if not has_grouped_children:
        return ''.join(flat_item(level, identifier, label) for level, identifier, label in sections)

    items: list[str] = []
    index = 0
    total = len(sections)
    while index < total:
        level, identifier, label = sections[index]
        if level != 2:
            items.append(flat_item(level, identifier, label))
            index += 1
            continue
        children = []
        cursor = index + 1
        while cursor < total and sections[cursor][0] > 2:
            children.append(sections[cursor])
            cursor += 1
        if not children:
            items.append(flat_item(level, identifier, label))
        else:
            nested = ''.join(flat_item(child_level, child_id, child_label)
                             for child_level, child_id, child_label in children)
            summary_label = escape(words["reader_subsections_of"].replace("{label}", label), quote=True)
            items.append(
                '<li class="publication-reader__section-level-2 publication-reader__toc-chapter">'
                + item_link(identifier, label)
                + '<details class="publication-reader__toc-group">'
                + '<summary aria-label="' + summary_label + '"></summary>'
                + '<ol>' + nested + '</ol></details></li>'
            )
        index = cursor
    return ''.join(items)


def wrap(content: str, context: dict, route: str, action: str = "", strings: dict | None = None) -> str:
    """Surround the exact source rendering with static, accessible navigation.

    The toolbar is one line: previous, the document selector and next, then
    the page actions at its end (guidance/corpus-browser-vision.md, "Page
    actions", 2026-11-17). `action` is the page's Generate PDF link
    (`_native_print.reader_action_link`); it leads those actions, before Copy
    section link. Previous and Next show a short word; their accessible names
    keep the full phrase, and the selector's name is its `aria-label`.

    `strings` is the page language's string table when that is not the
    default language; the reader's words then come from it, and the script's
    words travel in `data-reader-strings`.
    """
    words = strings or ENGLISH
    def link(target):
        return escape(posixpath.relpath(target, posixpath.dirname(route) or "."), quote=True)

    current = context["current"]
    provider = {"gpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini"}.get(context["provider"], context["provider"])
    proper = context["kind"].startswith("proper-")
    choices = context["choices"]
    position = next(index for index, row in enumerate(choices) if row["owner"] == context["owner"])
    browse = []
    for index, direction in ((position - 1, "previous"), (position + 1, "next")):
        if 0 <= index < len(choices):
            choice = choices[index]
            suffix = f" — {choice['label']}" if choice["fallback"] else ""
            text = words[f"reader_{direction}_" + ("celebration" if proper else "document")]
            browse.append((direction, '<a class="publication-reader__adjacent" rel="' +
                           ("prev" if direction == "previous" else "next") + '" href="' + link(choice["href"]) +
                           '" title="' + escape(choice["title"] + suffix, quote=True) + '" aria-label="' +
                           escape(text + suffix, quote=True) + '"><span class="publication-reader__adjacent-label">' +
                           escape(words["reader_" + direction]) + '</span></a>'))
    before = next((markup for direction, markup in browse if direction == "previous"), '')
    after = next((markup for direction, markup in browse if direction == "next"), '')
    selector = ''
    if len(choices) > 1:
        shared_prefix = _shared_colon_prefix([choice["title"] for choice in choices])
        options = []
        for choice in choices:
            selected = ' selected' if choice["owner"] == context["owner"] else ''
            full_label = choice["title"] + (" — " + choice["label"] if choice["fallback"] else '')
            display_title = choice["title"][len(shared_prefix):] if shared_prefix else choice["title"]
            option_label = display_title + (" — " + choice["label"] if choice["fallback"] else '')
            title_attr = ' title="' + escape(full_label, quote=True) + '"' if shared_prefix else ''
            options.append('<option value="' + link(choice["href"]) + '"' + title_attr + selected + '>' + escape(option_label) + '</option>')
        selector_label = escape(words["reader_select_celebration"] if proper else words["reader_select_document"], quote=True)
        selector = ('<label class="publication-reader__document" hidden>'
                    '<span class="publication-reader__field-name">' + selector_label + '</span>'
                    '<select data-reader-document-select aria-label="' + selector_label + '">' + ''.join(options) + '</select></label>')
    parsed = _Sections(content)
    sections = parsed.sections
    thin_print = route.startswith("print/") and not sections
    content_id = "reader-content"
    suffix = 2
    while content_id in parsed.ids:
        content_id = "reader-content-" + str(suffix)
        suffix += 1

    browse_markup = '<div class="publication-reader__browse">' + before + selector + after + '</div>' if (before or selector or after) else ''
    copy_button = ('' if thin_print else
                   '<button type="button" class="page-action page-action--copy" data-reader-copy-link hidden>' + escape(words["reader_copy_section_link"]) + '</button>')
    actions_markup = (
        '<div class="publication-reader__actions page-actions">' + action + copy_button
        + '<span data-reader-status role="status" aria-live="polite"></span></div>'
        if (action or copy_button) else ''
    )
    progress_markup = '' if thin_print else '<progress data-reader-progress max="100" value="0" aria-label="' + escape(words["reader_progress"], quote=True) + '"></progress>'
    toolbar_markup = (
        '<div class="publication-reader__toolbar">' + browse_markup + actions_markup + progress_markup + '</div>'
        if (browse_markup or actions_markup) else ''
    )
    identity_markup = '' if thin_print else '<p class="publication-reader__identity">' + escape(provider) + ' · ' + escape(current["label"]) + '</p>'
    if len(context["outputs"]) > 1:
        treatments = ''.join('<a href="' + link(output["href"]) + '"' +
                             (' aria-current="page"' if output["key"] == current["key"] and output["href"] == route else '') + '>' +
                             escape(output["label"]) + '</a>' for output in context["outputs"])
        treatments_markup = '<nav class="publication-reader__treatments" aria-label="' + escape(words["reader_treatments"], quote=True) + '">' + treatments + '</nav>'
    else:
        treatments_markup = ''

    if thin_print:
        toc_markup = ''
    else:
        contents = _render_toc_items(sections, words)
        if not contents:
            contents = ('<li><a data-reader-section href="#' + content_id + '">'
                        + escape(words["reader_document"]) + '</a></li>')
        toc_markup = (
            '<details class="publication-reader__toc" data-reader-toc data-reader-contents open><summary>'
            + escape(words["reader_contents"]) + '</summary>'
            '<nav aria-label="' + escape(words["reader_document_sections"], quote=True) + '"><ol>'
            + contents + '</ol></nav></details>'
        )
    script_strings = ('' if strings is None else ' data-reader-strings="' + escape(json.dumps(
        {name: strings[key] for name, key in SCRIPT_STRINGS.items()}, ensure_ascii=False), quote=True) + '"')
    return (
        '<div class="publication-reader"' + script_strings + '>'
        + toolbar_markup
        + identity_markup
        + treatments_markup
        + '<div class="publication-reader__layout">'
        + toc_markup
        + '<div class="publication-reader__content" data-reader-content id="' + content_id + '">' + content + '</div>'
        + '</div></div>'
    )
