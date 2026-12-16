"""The screens a Spanish (es-US) proper-study leaf is held to.

`tools/check-content-preflight` imports this module. Every check here asks
`scripts/_site_languages.py` which language a leaf is published in and runs
only over an es-US leaf; an en-US leaf is told "not applicable: publication
language en-US" and nothing Spanish is read into it.

Four checks live here, each over the study's *own* Spanish prose:

- `spanish-verb-forms`: the reader is addressed with ustedes, as the
  bishops' Spanish readings for the United States address him, so the
  vosotros pronouns, possessives, clitic, endings and a closed list of
  imperatives are refused in the study's own words;
- `english-leakage`: English Mass-part names, runs of English function
  words and untranslated headings;
- `citation-format`: Scripture cited in English shape (`Is 63:16`, `Ps 80`,
  `Mark 13:33`) instead of the Spanish one (`Is 63, 16b-17. 19b`,
  `Sal 79 (80)`);
- `quotation-sources`: every Spanish block quotation names a rendering
  recorded in `research/renderings.toml`, and no rendering rests on an English
  witness.

What is the study's own prose, and what is a witness's words, is settled
once in `own_prose`: a `spanishwitness` environment and a quotation in
`«...»`, `“...”` or ``` ``...'' ``` are a witness's words (Torres Amat says
vosotros, and the study quotes him), and so are `\\latin{...}`, comments,
`\\work{...}` titles, URLs, identifiers and labels. `spanish-verb-forms`
alone also reads the bodies of the study's own renderings (voice
`own-rendering`), which are its Spanish and say ustedes. The generated
Scriptural Date and Location page and its table are a projection with a
check of their own and are not read. What is cut is replaced by spaces, newlines kept, so a
refusal names the line an editor shows.

The vocabulary each screen refuses, with the source for each term, is
`src/sources/inventories/liturgical-terms-es-us-v1.toml`; the lists below are
the screens' copies and `tools/tests/test_spanish_screens.py` holds the two
to each other.
"""

from __future__ import annotations

import re
import tomllib
import unicodedata
from functools import lru_cache
from pathlib import Path

import _site_languages

SPANISH = "es-US"
TERMBASE = "src/sources/inventories/liturgical-terms-es-us-v1.toml"
RENDERINGS = "research/renderings.toml"


# --- Which language a leaf is in --------------------------------------------

def leaf_document(leaf: Path, root: Path) -> str:
    """The provider-relative leaf id, read off where the leaf sits."""
    try:
        parts = leaf.resolve().relative_to((root / "src").resolve()).parts
    except ValueError:
        return leaf.as_posix()
    return "/".join(parts[1:])


def leaf_language(leaf: Path, root: Path) -> str:
    """The leaf's publication language, as `_site_languages` decides it.

    A tree judged with `--root` that carries no site-languages record of its
    own (a synthetic test tree) is read against this checkout's record: the
    language of an identity is a fact about the site, not about the tree.
    """
    record_root = (root if (root / _site_languages.RECORD).is_file()
                   else _site_languages.ROOT)
    return _site_languages.publication_language(
        leaf_document(leaf, root), record_root)


def spanish(leaf: Path, root: Path) -> bool:
    return leaf_language(leaf, root) == SPANISH


def not_applicable(language: str) -> str:
    return f"not applicable: publication language {language}"


# --- What the study's own prose is ------------------------------------------

COMMENT = re.compile(r"(?<!\\)((?:\\\\)*)%[^\n]*")
WITNESS_ENVIRONMENTS = ("spanishwitness", "englishwitness", "latinproper", "quote",
                        "quotation", "verse")
# The four the contract forbids in an es-US leaf; `quotation-sources` refuses
# them, and the prose screens read none of them as the study's own words.
BARE_QUOTATIONS = ("quote", "quotation", "verse", "englishwitness")
ENVIRONMENT = re.compile(
    r"\\begin\{(" + "|".join(WITNESS_ENVIRONMENTS) + r")\}"
    r"(?P<body>.*?)\\end\{\1\}", re.S)
# A quotation never runs across a paragraph break; an unclosed mark therefore
# cuts at most one paragraph, never the rest of the file.
QUOTED = re.compile(
    r"«[^«»]*?»|“[^“”]*?”|``(?:(?!\n[ \t]*\n)(?!``).)*?''", re.S)
# Arguments that are not prose: what they hold is a key, a locator, Latin, or
# the title of a work, which is the work's own words.
OPAQUE = re.compile(
    r"\\(?:latin|work|texttt|nolinkurl|url|href|sourceurl|label|zlabel|ref"
    r"|pageref|nameref|autoref|cref|Cref|input|include|bid|begin|end"
    r"|hypersetup|cue|properrefs|wlocus|textsuperscript|runninghead)\s*\{")
# `\properlane{key}{Title}`: the key is opaque, the title is a heading.
LANE_KEY = re.compile(r"\\properlane\s*\{")
COMMAND = re.compile(r"\\[A-Za-z@]+\*?|\\.")
GENERATED_FILES = ("research/chronology-table.tex",
                   "research/chronology-annotations.tex")


def generated(leaf: Path, path: Path) -> bool:
    """The generated Scriptural Date and Location page and the files it reads."""
    try:
        relative = path.resolve().relative_to(leaf.resolve()).as_posix()
    except ValueError:
        return False
    return relative.startswith("generated/") or relative in GENERATED_FILES


def _blank(text: str, start: int, stop: int) -> str:
    return (text[:start]
            + "".join(" " if ch != "\n" else ch for ch in text[start:stop])
            + text[stop:])


def _closing(text: str, opening: int) -> int:
    """The offset just past the brace group opening at `opening`."""
    depth, index = 0, opening
    while index < len(text):
        character = text[index]
        if character == "\\":
            index += 2
            continue
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return index + 1
        index += 1
    return len(text)


def uncommented(text: str) -> str:
    return COMMENT.sub(
        lambda hit: hit.group(1) + " " * (len(hit.group(0)) - len(hit.group(1))),
        text)


def own_prose(text: str, *, keep_markup: bool = False) -> str:
    """The study's own words, every offset and newline of `text` kept.

    `keep_markup` leaves command names and braces standing, for the screens
    that read a heading's argument; otherwise markup becomes spaces too.
    """
    text = uncommented(text)
    for hit in list(ENVIRONMENT.finditer(text)):
        text = _blank(text, hit.start(), hit.end())
    for hit in list(QUOTED.finditer(text)):
        text = _blank(text, hit.start(), hit.end())
    while True:
        hit = OPAQUE.search(text)
        if not hit:
            break
        text = _blank(text, hit.start(), _closing(text, hit.end() - 1))
    for hit in list(LANE_KEY.finditer(text)):
        stop = _closing(text, hit.end() - 1)
        text = _blank(text, hit.start(), stop)
    if keep_markup:
        return text
    text = COMMAND.sub(lambda m: " " * len(m.group(0)), text)
    return text.replace("{", " ").replace("}", " ").replace("~", " ")


def line_of(text: str, at: int) -> int:
    return text.count("\n", 0, at) + 1


def fold(text: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFD", text)
                   if unicodedata.category(ch) != "Mn").lower()


# --- spanish-verb-forms -----------------------------------------------------

VOSOTROS_PRONOUNS = ("vosotros", "vosotras")
VOSOTROS_POSSESSIVES = ("vuestro", "vuestra", "vuestros", "vuestras")
VOSOTROS_CLITIC = ("os",)
# Endings that only the vosotros paradigm has. The accented present and
# future endings, and the imperfect and subjunctive endings in -ais/-eis
# that follow a fixed stem vowel.
VOSOTROS_ENDINGS = ("áis", "éis", "ís", "abais", "íais", "arais", "ierais",
                    "aseis", "ieseis", "areis", "iereis",
                    "asteis", "isteis", "ísteis")
# Monosyllabic and irregular vosotros verb forms that carry no accent mark and
# do not end in a fixed VOSOTROS_ENDINGS suffix.
VOSOTROS_IRREGULARS = ("sois", "vais", "dais", "veis", "erais", "ibais")
# Nouns and numerals that end in -ís or -éis and are not vosotros verb forms.
# (`Asís` is handled contextually in `verb_form_problems` so lowercase verb
# `asís` of asir stays refused while `de/en/a Asís` is allowed.)
NOT_VERBS = frozenset({
    "dieciséis", "veintiséis",
    "país", "anís", "cutís", "parís", "luís", "heraís",
    "maravedís", "adonís", "tamarís", "colibrís",
    "rabís", "israelís", "sefardís", "rubís", "esquís", "maniquís",
    "jabalís", "bisturís", "marroquís", "parchís", "iranís", "iraquís",
    "yemenís", "ceutís", "alhelís", "frenesís", "carmesís", "popurrís",
    "berberís", "zahorís", "manís", "ajís", "guaranís",
    "lis", "tris", "bis", "chis",
})
# Nouns and proper names ending in -aos that are not -ar reflexive imperatives.
NOT_AOS_VERBS = frozenset({
    "caos", "baos", "naos", "laos", "taos", "paos",
    "cacaos", "bacalaos", "saraos", "calaos", "talaos", "graos", "praos",
    "chaos", "curazaos", "menelaos", "nicolaos", "estanislaos", "ladislaos",
    "wenceslaos",
})
# Enclitic vosotros imperatives: -ad/-ed/-id/-íd + object pronoun
# (miradlo, hacedlo, escuchadme, dadnos, decidnos, oídlo).
VOSOTROS_ENCLITIC_IMPERATIVE = re.compile(
    r"\A[^\W\d_]+(?:ad|ed|id|íd)(?:lo|la|los|las|le|les|me|nos)\Z"
)
# Enumerated -er (-eos) and -ir (-íos) reflexive vosotros imperatives. Blanket
# -eos/-íos suffix matching cannot be used because Spanish has an open class of
# common nouns and adjectives in -eos/-íos (hebreos, fariseos, caldeos, deseos,
# aéreos, contemporáneos, idóneos, judíos, impíos, ríos, vacíos, desvíos, ...).
VOSOTROS_REFLEXIVE_EOS_IOS = frozenset({
    "poneos", "disponeos", "componeos", "oponeos", "proponeos", "exponeos",
    "imponeos", "volveos", "devolveos", "envolveos", "revolveos", "resolveos",
    "deteneos", "absteneos", "manteneos", "sosteneos", "conteneos", "ateneos",
    "haceos", "deshaceos", "moveos", "conmoveos", "cogeos", "acogeos",
    "recogeos", "protegeos", "meteos", "someteos", "comprometeos", "escondeos",
    "defendeos", "extendeos", "atendeos", "entendeos", "tendeos",
    "desprendeos", "temeos", "creeos", "veos", "proveeos", "traeos", "caeos",
    "doleos", "atreveos", "bebeos", "comeos", "rompeos", "perdeos", "vendeos",
    "venceos", "convenceos", "compadeceos", "fortaleceos", "obedeceos",
    "conoceos", "reconoceos", "ofreceos", "pareceos", "permaneceos",
    "complaceos", "enriqueceos", "estableceos", "entristeceos",
    "convertíos", "vestíos", "revestíos", "desvestíos", "arrepentíos",
    "reuníos", "uníos", "ceñíos", "rendíos", "decidíos", "dirigíos",
    "erguíos", "eximíos", "fundíos", "confundíos", "heríos", "hundíos",
    "instruíos", "construíos", "destruíos", "huíos", "conducíos",
    "introducíos", "medíos", "moríos", "nutríos", "oíos", "partíos",
    "repartíos", "compartíos", "pedíos", "despedíos", "percibíos", "recibíos",
    "permitíos", "persuadíos", "preveníos", "veníos", "referíos", "reíos",
    "sonreíos", "repetíos", "resistíos", "resumíos", "consumíos", "salíos",
    "seguíos", "sentíos", "servíos", "subíos", "sumíos", "teñíos", "vivíos",
    "dormíos", "abríos", "cubríos", "descubríos", "escribíos", "inscribíos",
    "divertíos", "advertíos", "sacudíos", "corregíos", "elegíos", "afligíos",
    "sumergíos", "ungíos", "abatíos", "combatíos", "redimíos", "dividíos",
})
# The imperatives a liturgical text puts in the plural, closed: `id`, `sed`
# and `creed` are left out because Latin and English print them too.
VOSOTROS_IMPERATIVES = (
    "velad", "estad", "mirad", "preparad", "allanad", "enderezad", "venid",
    "haced", "decid", "oíd", "escuchad", "levantad", "orad", "vigilad",
    "aguardad", "esperad", "consolad", "abrid", "tomad", "comed", "bebed",
    "guardad", "amad", "perdonad", "dad", "andad", "buscad", "llamad",
    "pedid", "temed", "gozad", "alzad", "cantad", "aclamad", "bendecid",
    "alabad", "servid", "seguid", "recibid", "permaneced", "vivid",
    "despertad", "sabed", "convertíos", "alegraos", "levantaos", "preparaos",
    "regocijaos", "consolaos", "vestíos", "quedaos", "estaos")
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)?")


def vosotros_form(word: str, after: str) -> str | None:
    """Which vosotros form `word` is, or None. `after` is the text after it."""
    lower = word.lower()
    if lower in VOSOTROS_PRONOUNS:
        return "the pronoun"
    if lower in VOSOTROS_POSSESSIVES:
        return "the possessive"
    if lower in VOSOTROS_CLITIC:
        # `Os 6, 1` is the prophet Hosea, cited.
        if word == "Os" and re.match(r"[\s~.]*\d", after):
            return None
        return "the clitic"
    if lower in VOSOTROS_IRREGULARS:
        return "the irregular verb"
    if lower in VOSOTROS_IMPERATIVES:
        return "the imperative"
    if lower in VOSOTROS_REFLEXIVE_EOS_IOS or (
            lower.endswith("aos") and len(lower) >= 4
            and lower not in NOT_AOS_VERBS):
        return "the reflexive imperative"
    if VOSOTROS_ENCLITIC_IMPERATIVE.fullmatch(lower):
        return "the enclitic imperative"
    if len(lower) >= 4 and lower not in NOT_VERBS:
        for ending in VOSOTROS_ENDINGS:
            min_stem = 1 if len(ending) >= 4 else 2
            if lower.endswith(ending) and len(lower) >= len(ending) + min_stem:
                return "the verb ending"
    return None


def own_rendering_keys(leaf: Path) -> frozenset[str]:
    """The keys `research/renderings.toml` records as the study's own renderings.

    An unreadable record yields none: `quotation-sources` owns its refusal.
    """
    try:
        data = tomllib.loads((leaf / RENDERINGS).read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return frozenset()
    rows = data.get("renderings", [])
    if not isinstance(rows, list):
        return frozenset()
    return frozenset(row["key"] for row in rows
                     if isinstance(row, dict) and isinstance(row.get("key"), str)
                     and row.get("voice") == "own-rendering")


def opened_renderings(text: str, keys: frozenset[str]
                      ) -> tuple[str, list[tuple[int, int, str]]]:
    """`text` with each `spanishwitness` whose key is in `keys` opened.

    Its markers and arguments become spaces, so its body reads as the study's
    own prose; quotations inside it stay a witness's words. Offsets are kept.
    Returns the text and each opened body's `(start, stop, key)`.
    """
    clean = uncommented(text)
    opened = []
    for hit in reversed(list(ENVIRONMENT.finditer(clean))):
        if hit.group(1) != "spanishwitness":
            continue
        arguments, at = [], hit.end(1) + 1
        for _ in range(2):
            while at < hit.end() and clean[at] in " \t\r\n":
                at += 1
            if at >= hit.end() or clean[at] != "{":
                arguments.append(None)
                continue
            stop = _closing(clean, at)
            arguments.append(clean[at + 1:stop - 1])
            at = stop
        if arguments[1] not in keys:
            continue
        end = hit.end() - len("\\end{spanishwitness}")
        clean = _blank(clean, end, hit.end())
        clean = _blank(clean, hit.start(), at)
        # If the entire own-rendering body is wrapped in outer block-level
        # guillemets «...», blank only those outer marks so own_prose()'s
        # QUOTED regex does not blank the whole rendering, while genuine inner
        # quotations «...» inside the body remain intact.
        body = clean[at:end]
        left_rel = len(body) - len(body.lstrip())
        right_rel = len(body.rstrip()) - 1
        while right_rel > left_rel and body[right_rel] in ".;:!?":
            right_rel -= 1
        if (left_rel < right_rel and body[left_rel] == "«"
                and body[right_rel] == "»"):
            depth = 0
            wraps_all = True
            for idx in range(left_rel, right_rel + 1):
                ch = body[idx]
                if ch == "«":
                    depth += 1
                elif ch == "»":
                    depth -= 1
                    if depth == 0 and idx < right_rel:
                        wraps_all = False
                        break
            if wraps_all and depth == 0:
                clean = _blank(clean, at + right_rel, at + right_rel + 1)
                clean = _blank(clean, at + left_rel, at + left_rel + 1)
        opened.append((at, end, arguments[1]))
    return clean, opened


def verb_form_problems(where: str, text: str,
                       own_renderings: frozenset[str] = frozenset()
                       ) -> list[str]:
    """Vosotros forms in the study's own Spanish.

    That is its prose and the bodies of its own renderings, the
    `spanishwitness` blocks whose keys `own_renderings` names: an own
    rendering is the study's Spanish, and where its original addresses hearers
    in the plural it says ustedes. A published translation and Scripture keep
    their own forms and are not read.
    """
    text, opened = opened_renderings(text, own_renderings)
    words = own_prose(text)
    problems = []
    for hit in WORD.finditer(words):
        # The place name in «san Francisco de Asís» is also the form
        # «asís» of asir. Keep checking the verb outside the place name.
        if hit.group() == "Asís" and re.search(r"\b(?:de|en|a)[\s~]+$", words[:hit.start()]):
            continue
        # Keep «adís» (adir) distinct from the first word of «Adís Abeba».
        if hit.group() == "Adís" and re.match(r"[\s~]+Abeba\b", words[hit.end():]):
            continue
        form = vosotros_form(hit.group(0), words[hit.end():hit.end() + 6])
        if form is None:
            continue
        line = line_of(words, hit.start())
        key = next((key for start, stop, key in opened
                    if start <= hit.start() < stop), None)
        if key is not None:
            problems.append(
                f"{where}:{line}: the study's own rendering {key!r} uses "
                f"{form} of vosotros, {hit.group(0)!r}; an own rendering is "
                f"the study's Spanish and addresses plural hearers with "
                f"ustedes (\"velen\", \"ustedes\", \"su\", \"los\"). Only a "
                f"published translation or Scripture, recorded with that "
                f"voice, keeps its own vosotros")
            continue
        problems.append(
            f"{where}:{line}: the study's own Spanish "
            f"uses {form} of vosotros, {hit.group(0)!r}; es-US prose "
            f"addresses its readers with ustedes (\"velen\", \"ustedes\", "
            f"\"su\", \"los\"). A witness that says vosotros is quoted inside "
            f"spanishwitness or «...», never paraphrased in its person")
    return problems


# --- english-leakage --------------------------------------------------------

# English Mass-part names, with the Spanish name the study uses instead; the
# Spanish names and their sources are the termbase's.
ENGLISH_MASS_PARTS = {
    "Entrance Antiphon": "Antífona de entrada",
    "Collect": "Oración colecta",
    "Prayer over the Offerings": "Oración sobre las ofrendas",
    "Communion Antiphon": "Antífona de la Comunión",
    "Prayer after Communion": "Oración después de la Comunión",
    "Responsorial Psalm": "Salmo responsorial",
    "First Reading": "Primera lectura",
    "Second Reading": "Segunda lectura",
    "Gospel Acclamation": "Aclamación antes del Evangelio",
    "Alleluia Verse": "Aclamación antes del Evangelio",
    "Preface": "Prefacio",
    "Solemn Blessing": "Bendición solemne",
    "Homily": "Homilía",
    "Gospel": "Evangelio",
}
# 1962 Missale Romanum English Mass-part names that do not collide with valid
# Spanish words (e.g. "Gradual" is identical in both languages and is omitted).
# `Collect` stays in ENGLISH_MASS_PARTS with calendar-aware advice ("Colecta"
# on 1962 leaves vs. "Oración colecta" on postconciliar leaves).
ENGLISH_MASS_PARTS_1962_EXTRA = {
    "Introit": "Introito",
    "Epistle": "Epístola",
    "Tract": "Tracto",
    "Offertory": "Ofertorio",
    "Secret": "Secreta",
    "Postcommunion": "Poscomunión",
    "Last Gospel": "Último Evangelio",
}
_ALL_ENGLISH_MASS_PARTS = {**ENGLISH_MASS_PARTS, **ENGLISH_MASS_PARTS_1962_EXTRA}
# Longest first, so "Prayer after Communion" and "Last Gospel" are reported once.
MASS_PART = re.compile(
    r"(?<![^\W\d_])(" + "|".join(
        re.escape(term).replace(r"\ ", r"\s+")
        for term in sorted(_ALL_ENGLISH_MASS_PARTS, key=len, reverse=True))
    + r")s?(?![^\W\d_])", re.I)
# English function words that are not Spanish (nor common Latin) words.
# Left out because Spanish or Latin print them: a, no, me, he, son, con, de,
# la, se, es, en, in, has, his, can, so, do, et, ad, sed, non, est.
ENGLISH_STOPWORDS = frozenset("""
the of and to is was that this with for from by which who are were be been
have had it its her their our your they we you not but or as at on an into
upon there what when where will would shall should may might could him them
those these than then does did all any
""".split())
STOPWORD_RUN = 3
# Heading words no Spanish heading carries. "Note", "Notes", "Date" and
# "Index" are left out: Spanish and Latin print them.
ENGLISH_HEADING_WORDS = frozenset("""
references appendix scope qualifications sources introduction commentary
overview themes contents bibliography comparison interpretation
interpretations reading readings texts setting liturgical resolution
location scriptural proper sunday advent prayer prayers witnesses inventory
homily gospel collect preface the and of
""".split())
HEADING_CALL = re.compile(
    r"\\(?:chapter|section|subsection|subsubsection|paragraph|subparagraph)"
    r"\*?\s*(?:\[[^\]]*\]\s*)?\{"
    r"|\\properlane\s*\{[^{}]*\}\s*\{|\\runninghead\s*\{")


def _headings(text: str) -> list[tuple[int, str]]:
    """Every heading's argument, comments removed, at its offset."""
    clean = uncommented(text)
    found = []
    for hit in HEADING_CALL.finditer(clean):
        stop = _closing(clean, hit.end() - 1)
        found.append((hit.start(), clean[hit.end():stop - 1]))
    return found


def is_1962_leaf(leaf: Path, root: Path) -> bool:
    """Whether `leaf` belongs to the 1962 Roman Rite."""
    doc = leaf_document(leaf, root)
    return doc.startswith("liturgy/roman-rite/1962/") or "/liturgy/roman-rite/1962/" in doc


def leakage_problems(where: str, text: str, *, is_1962: bool = False) -> list[str]:
    words = own_prose(text)
    problems = []
    for hit in MASS_PART.finditer(words):
        term = " ".join(hit.group(1).split())
        if is_1962 and term.lower() == "collect":
            spanish_term = "Colecta"
        else:
            spanish_term = next(value for key, value in _ALL_ENGLISH_MASS_PARTS.items()
                                if key.lower() == term.lower())
        problems.append(
            f"{where}:{line_of(words, hit.start())}: English Mass-part name "
            f"{term!r} in Spanish prose; the Spanish Missal and Lectionary "
            f"call it {spanish_term!r}")
    run: list[re.Match] = []

    def close() -> None:
        if len(run) >= STOPWORD_RUN:
            phrase = " ".join(item.group(0) for item in run)
            problems.append(
                f"{where}:{line_of(words, run[0].start())}: a run of English "
                f"function words, {phrase!r}, stands in the study's own "
                f"Spanish; write it in Spanish, or quote the English witness "
                f"inside spanishwitness or «...» with its rendering recorded")
        run.clear()

    for hit in WORD.finditer(words):
        if run and words[run[-1].end():hit.start()].strip():
            close()
        if hit.group(0).lower() in ENGLISH_STOPWORDS:
            run.append(hit)
        else:
            close()
    close()
    for at, argument in _headings(text):
        heading = own_prose(argument)
        english = sorted({word for word in (fold(w) for w in
                                            WORD.findall(heading))
                          if word in ENGLISH_HEADING_WORDS})
        if english:
            problems.append(
                f"{where}:{line_of(text, at)}: heading "
                f"{' '.join(heading.split())!r} is not translated (English "
                f"{', '.join(english)}); an es-US leaf heads every section in "
                f"Spanish, its reference list \\section*{{Referencias}}")
    return problems


# --- citation-format --------------------------------------------------------

# The Spanish abbreviations an es-US leaf cites by. Several Spanish editions
# differ (`Rom`/`Rm`, `1 Cor`/`1 Co`, `Sab`/`Sb`, `Jer`/`Jr`), and each form
# is accepted; the termbase records which edition prints which.
SPANISH_BOOKS = {
    "Gn": "Gn", "Ex": "Ex", "Lv": "Lv", "Nm": "Nm", "Dt": "Dt", "Jos": "Jos",
    "Jue": "Jgs", "Rut": "Ru", "Sam": "Sm", "S": "Sm", "Re": "Kgs",
    "Cr": "Chr", "Esd": "Ezr", "Neh": "Neh", "Tob": "Tb", "Tb": "Tb",
    "Jdt": "Jdt", "Est": "Est", "Mac": "Mac", "Job": "Jb", "Jb": "Jb",
    "Sal": "Ps", "Prov": "Prv", "Pr": "Prv", "Ecl": "Qoh", "Qo": "Qoh",
    "Cant": "Cant", "Ct": "Cant", "Sab": "Wis", "Sb": "Wis", "Eclo": "Sir",
    "Si": "Sir", "Is": "Is", "Jer": "Jer", "Jr": "Jer", "Lam": "Lam",
    "Lm": "Lam", "Bar": "Bar", "Ba": "Bar", "Ez": "Ez", "Dn": "Dn",
    "Os": "Hos", "Jl": "Jl", "Am": "Am", "Abd": "Ob", "Jon": "Jon",
    "Miq": "Mi", "Mi": "Mi", "Nah": "Nah", "Na": "Nah", "Hab": "Hab",
    "Ha": "Hab", "Sof": "Zep", "Ag": "Hg", "Zac": "Zec", "Za": "Zec",
    "Mal": "Mal", "Ml": "Mal", "Mt": "Mt", "Mc": "Mk", "Lc": "Lk", "Jn": "Jn",
    "Hch": "Acts", "Rom": "Rom", "Rm": "Rom", "Cor": "Cor", "Co": "Cor",
    "Gál": "Gal", "Gal": "Gal", "Ga": "Gal", "Ef": "Eph", "Flp": "Phil",
    "Col": "Col", "Tes": "Thes", "Ts": "Thes", "Tim": "Tim", "Tm": "Tim",
    "Tit": "Ti", "Tt": "Ti", "Flm": "Phlm", "Heb": "Heb", "Hb": "Heb",
    "Sant": "Jas", "St": "Jas", "Pe": "Pt", "Pd": "Pt", "Jds": "Jude",
    "Judas": "Jude", "Ap": "Rev",
}
# Full Spanish book names (beyond the termbase abbreviations in SPANISH_BOOKS)
# so `citation-format` catches colon citations like `Isaías 63:16-17`,
# `Marcos 13:33-37`, and `Salmo 79:2`, and `english_loci` rewrites Spanish
# full-name citations (`Isaías 63, 16-17`) for `references-used`.
SPANISH_BOOK_NAMES = {
    "Génesis": "Gn", "Éxodo": "Ex", "Levítico": "Lv", "Números": "Nm",
    "Deuteronomio": "Dt", "Josué": "Jos", "Jueces": "Jgs", "Samuel": "Sm",
    "Reyes": "Kgs", "Crónicas": "Chr", "Esdras": "Ezr", "Nehemías": "Neh",
    "Tobías": "Tb", "Judit": "Jdt", "Ester": "Est", "Macabeos": "Mac",
    "Salmo": "Ps", "Salmos": "Ps", "salmo": "Ps", "salmos": "Ps",
    "Proverbios": "Prv", "Eclesiastés": "Qoh", "Cohélet": "Qoh",
    "Cantar de los Cantares": "Cant", "Cantar": "Cant", "Sabiduría": "Wis",
    "Eclesiástico": "Sir", "Sirácida": "Sir", "Sirácide": "Sir",
    "Isaías": "Is", "Jeremías": "Jer", "Lamentaciones": "Lam", "Baruc": "Bar",
    "Ezequiel": "Ez", "Daniel": "Dn", "Oseas": "Hos", "Joel": "Jl",
    "Amós": "Am", "Abdías": "Ob", "Jonás": "Jon", "Miqueas": "Mi",
    "Nahúm": "Nah", "Habacuc": "Hab", "Sofonías": "Zep", "Ageo": "Hg",
    "Zacarías": "Zec", "Malaquías": "Mal", "Mateo": "Mt", "Marcos": "Mk",
    "Lucas": "Lk", "Juan": "Jn", "Hechos de los Apóstoles": "Acts",
    "Hechos": "Acts", "Romanos": "Rom", "Corintios": "Cor", "Gálatas": "Gal",
    "Efesios": "Eph", "Filipenses": "Phil", "Colosenses": "Col",
    "Tesalonicenses": "Thes", "Timoteo": "Tim", "Tito": "Ti",
    "Filemón": "Phlm", "Hebreos": "Heb", "Santiago": "Jas", "Pedro": "Pt",
    "Apocalipsis": "Rev",
}
_SPANISH_BOOK_MAP = {**SPANISH_BOOKS, **SPANISH_BOOK_NAMES}
# The English and Douay forms a Spanish citation never uses. Forms both
# languages print (`Mt`, `Jn`, `Is`, `Rom`, `Heb`, `Col`, `Mal`, `Am`,
# `Daniel`) are not refused as English book names.
ENGLISH_BOOKS = (
    "Gen", "Genesis", "Exod", "Exodus", "Lev", "Leviticus", "Num", "Numbers",
    "Deut", "Deuteronomy", "Josh", "Joshua", "Judg", "Judges", "Ruth", "Sm",
    "Kgs", "Kings", "Chr", "Chron", "Chronicles", "Paralipomenon", "Ezra",
    "Nehemiah", "Tobit", "Judith", "Esth", "Esther", "Macc", "Maccabees",
    "Jb", "Ps", "Pss", "Psalm", "Psalms", "Prv", "Proverbs", "Eccl", "Eccles",
    "Ecclesiastes", "Qoh", "Sg", "Song", "Wis", "Wisdom", "Sirach", "Ecclus",
    "Ecclesiasticus", "Isa", "Isaiah", "Isaias", "Jeremiah", "Jeremias",
    "Lamentations", "Baruch", "Ezek", "Ezekiel", "Ezechiel", "Dan", "Daniel",
    "Hos", "Hosea", "Osee", "Obadiah", "Jonah", "Mic", "Micah", "Zeph",
    "Zephaniah", "Hag", "Haggai", "Zech", "Zechariah", "Malachi", "Matt",
    "Matthew", "Mk", "Mark", "Lk", "Luke", "John", "Acts", "Romans",
    "Corinthians", "Galatians", "Eph", "Ephesians", "Phil", "Philippians",
    "Colossians", "Thess", "Thessalonians", "Timothy", "Ti", "Titus", "Philem",
    "Phlm", "Hebrews", "Jas", "James", "Pt", "Pet", "Peter", "Jude", "Rev",
    "Revelation", "Apoc", "Apocalypse")
_ALL_BOOKS = sorted(set(_SPANISH_BOOK_MAP) | set(ENGLISH_BOOKS), key=len,
                    reverse=True)
SPACE = r"[ \t~\u00a0]*"
BOOK = r"(?:" + "|".join(
    re.escape(book).replace(r"\ ", r"[ \t~\u00a0]+") for book in _ALL_BOOKS
) + r")"
# A book, then a number: `1 Cor 1, 3`, `Isa. 63:16`, `Ps~80`.
CITED_BOOK = re.compile(
    r"(?<![\w.])(?:[1-4]" + SPACE + r")?(" + BOOK + r")\.?" + SPACE
    + r"(?=\d)")
# How far a reported citation reaches: its numbers and their punctuation.
CITED_REACH = re.compile(r"[0-9a-d:,;. \t~\u2013-]*")
COLON_VERSE = re.compile(r"\d+" + SPACE + r":" + SPACE + r"\d")
PSALM = re.compile(
    r"(?<![\w.])(?:Sal|Salmos?|salmos?)\.?" + SPACE + r"(\d+)(?![\d:])")
SECOND_NUMBER = re.compile(SPACE + r"\(" + SPACE + r"\d+" + SPACE + r"\)")
# A leaf that names the numbering it follows once need not print both.
NUMBERING_STATED = re.compile(
    r"numeraci[oó]n\s+(?:de\s+los\s+salmos\s+)?(?:es\s+la\s+)?"
    r"(?:de\s+la\s+|del\s+|de\s+los\s+)?"
    r"(?:Vulgata|griega|hebrea|Setenta|LXX|Septuaginta|masor[eé]tica"
    r"|lit[uú]rgica|Leccionario|Neovulgata|Nova\s+Vulgata)", re.I)
# Psalms that have the same number in both numberings.
SAME_IN_BOTH = frozenset(range(1, 9)) | {148, 149, 150}


def numbering_stated(texts: list[str]) -> bool:
    return any(NUMBERING_STATED.search(own_prose(text)) for text in texts)


def citation_problems(where: str, text: str, stated: bool) -> list[str]:
    words = own_prose(text)
    problems = []
    for hit in CITED_BOOK.finditer(words):
        book = " ".join(
            hit.group(1).replace("~", " ").replace("\u00a0", " ").split())
        tail = words[hit.end():hit.end() + 24]
        reach = CITED_REACH.match(words, hit.end())
        cited = " ".join(words[hit.start():reach.end()].split()).rstrip(
            " ,.;")
        if book in ENGLISH_BOOKS and book not in _SPANISH_BOOK_MAP:
            problems.append(
                f"{where}:{line_of(words, hit.start())}: {cited!r} cites by "
                f"the English book name {book!r}; es-US prose cites by the "
                f"Spanish abbreviation, as \"Is 63, 16b-17. 19b\", "
                f"\"Mc 13, 33-37\", \"Sal 79 (80)\"")
            continue
        if COLON_VERSE.match(tail):
            problems.append(
                f"{where}:{line_of(words, hit.start())}: {cited!r} separates "
                f"chapter and verse with a colon; es-US prose writes chapter, "
                f"verse with a comma and joins verses with a period, as "
                f"\"Is 63, 16b-17. 19b; 64, 2b-7\"")
    if not stated:
        for hit in PSALM.finditer(words):
            number = int(hit.group(1))
            if number in SAME_IN_BOTH:
                continue
            if SECOND_NUMBER.match(words, hit.end()):
                continue
            cited = " ".join(words[hit.start():hit.end()].split())
            problems.append(
                f"{where}:{line_of(words, hit.start())}: {cited!r} gives one "
                f"numbering of the psalm; print both, as \"Sal 79 (80)\", or "
                f"name once in the leaf which numbering it follows")
    return problems


# --- Spanish loci for references-used ---------------------------------------

DASH = r"(?:-{1,3}|[\u2010-\u2015\u2212])"
LETTERS = r"(?:[a-d]{1,3}(?![\w]))?"
VERSES = (r"\d+" + LETTERS + r"(?:" + SPACE + DASH + SPACE + r"\d+" + LETTERS
          + r")?(?:(?:" + SPACE + r"[.]|[ \t~]+y)" + SPACE + r"\d+" + LETTERS + r"(?:"
          + SPACE + DASH + SPACE + r"\d+" + LETTERS + r")?)*")
GROUP = re.compile(
    r"(\d+)(?:" + SPACE + r"\((\d+)\))?(?:" + SPACE + r"," + SPACE + r"("
    + VERSES + r"))?")
SPANISH_CITATION = re.compile(
    r"(?<![\w.])((?:[1-4]" + SPACE + r")?)("
    + "|".join(
        re.escape(book).replace(r"\ ", r"[ \t~\u00a0]+")
        for book in sorted(_SPANISH_BOOK_MAP, key=len, reverse=True))
    + r")\.?(" + SPACE + r")(?=\d)")


def _verses(text: str) -> str:
    text = re.sub(r"(?<=\d)[a-d]{1,3}(?!\w)", "", text)
    text = re.sub(SPACE + DASH + SPACE, "-", text)
    return re.sub(r"(?:" + SPACE + r"\.|[ \t~]+y)" + SPACE, ", ", text)


def english_loci(text: str) -> str:
    """Spanish Scripture citations rewritten in the shapes the locus test reads.

    `references-used` parses loci as `Book chapter:verse`, with the corpus's
    English abbreviations. An es-US leaf writes `Is 63, 16b-17. 19b; 64, 2b-7`
    and `Sal 79 (80), 2`, and the parser would read the comma as two psalms
    and say nothing. Only citations led by a Spanish book abbreviation or name
    are rewritten -- `Is 63:16-17, 19; 64:2-7`, `Ps 79:2 (80)` -- so the same
    rewriting applied to the References and to the body leaves both comparable
    and every other word where it was.
    """
    out, at = [], 0
    for hit in SPANISH_CITATION.finditer(text):
        if hit.start() < at:
            continue
        number, book, space = hit.group(1), hit.group(2), hit.group(3)
        book_key = " ".join(
            book.replace("~", " ").replace("\u00a0", " ").split())
        groups, cursor = [], hit.end()
        while True:
            group = GROUP.match(text, cursor)
            if group is None:
                break
            chapter, second, verses = group.groups()
            piece = chapter + (":" + _verses(verses) if verses else "")
            if second:
                piece += f" ({second})"
            groups.append(piece)
            cursor = group.end()
            more = re.match(SPACE + r";" + SPACE + r"(?=\d+(?!" + SPACE
                            + r"[A-Za-z]))", text[cursor:])
            if more is None:
                break
            cursor += more.end()
        if not groups:
            continue
        out.append(text[at:hit.start()])
        out.append(number + _SPANISH_BOOK_MAP[book_key] + (space or " ")
                   + "; ".join(groups))
        at = cursor
    out.append(text[at:])
    return "".join(out)


# Words a Spanish References entry shares with any Spanish body without
# citing it: the Spanish counterparts of the preflight's COMMON and GENERIC.
# Accents folded, as the preflight folds the words it compares.
COMMON = frozenset("""
sobre despues tambien entre otro otra otros otras antes ambos ambas aqui
este esta estos estas esos esas aquel aquella solo mismo misma mismos
tales cual cuales cuando mientras donde como pero porque para desde hasta
segun contra hacia sino nuestro nuestra abadia americana americano archivo
libros britanico hermanos ciudad colegio compania derechos autor dominio
editado editada edicion ediciones editor editores editorial ingles facsimil
primera primero frances aleman griego internet italiano enero febrero marzo
abril mayo junio julio agosto septiembre setiembre octubre noviembre
diciembre latin latino limitada londres nueva nuevo nota notas linea pagina
paginas parte partes prensa impreso impresa imprenta proyecto publico
publica reimpresion roma segunda segundo serie sociedad hijos espanol
espanola texto textos tercera tercero cuarta quinta sexta septima octava
novena decima traducido traducida traduccion traductor traductora
universidad vaticano vaticana viena tomo tomos volumen volumenes santo santa
obra obras madrid barcelona mexico buenos aires biblioteca consultado
consulta version digital sitio conferencia episcopal estados unidos
""".split())
GENERIC = frozenset("""
introito colecta colectas epistola gradual aleluya tracto secuencia
evangelio ofertorio secreta prefacio comunion poscomunion antifona antifonas
domingo domingos pentecostes adviento cuaresma pascua semana ordinario
fiesta solemnidad libro historico historica historia exacto exacta grande
iglesia misa testigo testigos oracion ofrendas entrada lectura lecturas
salmo salmos responsorial aclamacion homilia bendicion solemne
acts phil thes phlm jude cant
""".split())
REFERENCES_HEADING = "Referencias"


# --- Spanish structural meta-labels -----------------------------------------

STRUCTURAL_LABELS = frozenset({
    "mapa del argumento",
    "tesis central",
    "tesis principal",
    "tesis rectora",
    "idea clave",
    "orden de lectura",
    "tesis",
})
PLAIN_RUN_IN = re.compile(
    r"(?im)^(?:[ \t]*\\(?:noindent|item)(?:\[[^\]]*\])?[ \t]*)*"
    r"(?P<label>mapa[ ~\t]+del[ ~\t]+argumento|tesis[ ~\t]+central"
    r"|tesis[ ~\t]+principal|tesis[ ~\t]+rectora|tesis|idea[ ~\t]+clave"
    r"|orden[ ~\t]+de[ ~\t]+lectura)[ \t]*"
    r"(?P<separator>:|\.|--|[\u2013\u2014])(?=[ \t]+\S)"
)


# --- quotation-sources ------------------------------------------------------

VOICES = ("published-translation", "own-rendering", "scripture-study-text")
ORIGINAL_LANGUAGES = ("la", "grc", "hbo", "arc", "syc")
# How the library spells each original language, where it differs.
LANGUAGE_ALIASES = {"eng": "en", "spa": "es", "he": "hbo", "iw": "hbo",
                    "syr": "syc", "lat": "la"}
ORIGINAL_NAMES = {"la": r"lat[ií]n", "grc": r"griego", "hbo": r"hebreo",
                  "arc": r"arameo", "syc": r"sir[ií]aco"}
OWN_LABEL = re.compile(r"\b(?:propia|del\s+estudio)\b", re.I)
RENDERING_FIELDS = {"key", "voice", "language", "source_id", "locus",
                    "translator", "original_source_id", "original_language",
                    "original_locus", "notes"}
KEY = re.compile(r"\A[a-z0-9][a-z0-9.-]*\Z")
WITNESS_OPEN = re.compile(r"\\begin\{spanishwitness\}")
BARE_OPEN = re.compile(r"\\begin\{(" + "|".join(BARE_QUOTATIONS) + r")\}")
RECORD_FIELDS = ("id", "record_type", "segment_id", "artifact_id",
                 "edition_id", "work_id", "language", "languages")
RECORD_FIELD = re.compile(
    r'^(id|record_type|segment_id|edition_id|artifact_id|work_id) = "([^"]*)"$'
    r'|^(language) = "([^"]*)"$|^(languages) = \[([^\]]*)\]$')
_BCP47_TAG = re.compile(
    r"\A([A-Za-z]{2,3})(?:[-_](?:[A-Z][a-z]{3}|[A-Z]{2}|[0-9]{3}))+\Z"
)
_UNDERSCORE_TAG = re.compile(r"\A([A-Za-z]{2,3})(?:_[a-zA-Z0-9]{2,4})+\Z")
_LOWER_NON_ISO639_REGIONS = frozenset({
    "us", "gb", "mx", "au", "nz", "pr", "pe", "ec", "gt", "bo", "do",
    "hn", "py", "ni", "uy", "cn", "tw", "hk", "sg", "ph", "cl", "ve",
})
_LIST_TAG = re.compile(r"\A([a-z]{2,3})(?:[-_][a-z0-9]{2,8})*\Z")
_PARSED_RECORD_CACHE: dict[Path, tuple[tuple[int, int], dict | None]] = {}


def spanish_witnesses(text: str) -> list[tuple[int, str | None, str | None]]:
    """Every `spanishwitness`: `(offset, label, key)`, None for a missing one."""
    clean = uncommented(text)
    found = []
    for hit in WITNESS_OPEN.finditer(clean):
        arguments, at = [], hit.end()
        for _ in range(2):
            while at < len(clean) and clean[at] in " \t\r\n":
                at += 1
            if at >= len(clean) or clean[at] != "{":
                arguments.append(None)
                continue
            stop = _closing(clean, at)
            arguments.append(clean[at + 1:stop - 1])
            at = stop
        found.append((hit.start(), arguments[0], arguments[1]))
    return found


def bare_quotations(text: str) -> list[tuple[int, str]]:
    clean = uncommented(text)
    return [(hit.start(), hit.group(1)) for hit in BARE_OPEN.finditer(clean)]


def language_codes(value) -> frozenset[str] | None:
    """A registered language field as a set of primary codes, or None.

    Parses BCP 47 primary subtags (`en-US`, `en-GB`, `es-419`, `grc-Latn`,
    `zh_cn`) while preserving lowercase hyphenated bilingual strings (`la-en`,
    `grc-la`, `cop-ar`) as multiple language codes.
    """
    if value is None:
        return None
    codes = set()
    if isinstance(value, list):
        for item in value:
            if not isinstance(item, str):
                return None
            token = item.strip().strip('"').lower()
            if not token:
                continue
            hit = _LIST_TAG.fullmatch(token)
            if hit is None:
                return None
            primary = hit.group(1)
            codes.add(LANGUAGE_ALIASES.get(primary, primary))
        return frozenset(codes) or None
    if not isinstance(value, str):
        return None
    for raw in re.split(r"[;,\s]+", value.strip()):
        token = raw.strip().strip('"')
        if not token:
            continue
        hit = _BCP47_TAG.fullmatch(token) or _UNDERSCORE_TAG.fullmatch(token)
        if hit is not None:
            primary = hit.group(1).lower()
            codes.add(LANGUAGE_ALIASES.get(primary, primary))
            continue
        lowered = token.lower()
        if re.fullmatch(r"[a-z]{2,3}", lowered):
            codes.add(LANGUAGE_ALIASES.get(lowered, lowered))
            continue
        if "-" in lowered:
            subtags = lowered.split("-")
            if (len(subtags) == 2 and re.fullmatch(r"[a-z]{2,3}", subtags[0])
                    and subtags[1] in _LOWER_NON_ISO639_REGIONS):
                codes.add(LANGUAGE_ALIASES.get(subtags[0], subtags[0]))
                continue
            if all(re.fullmatch(r"[a-z]{2,3}", part) for part in subtags):
                for part in subtags:
                    codes.add(LANGUAGE_ALIASES.get(part, part))
                continue
        return None
    return frozenset(codes) or None


def _read_source_fields(path: Path) -> dict | None:
    try:
        stat = path.stat()
    except OSError:
        return None
    stamp = (stat.st_mtime_ns, stat.st_size)
    cached = _PARSED_RECORD_CACHE.get(path)
    if cached is not None and cached[0] == stamp:
        return cached[1]
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        _PARSED_RECORD_CACHE[path] = (stamp, None)
        return None
    record_id = data.get("id")
    if not isinstance(record_id, str) or not record_id:
        _PARSED_RECORD_CACHE[path] = (stamp, None)
        return None
    fields = {key: data[key] for key in RECORD_FIELDS if key in data}
    _PARSED_RECORD_CACHE[path] = (stamp, fields)
    return fields


class SourceIndex:
    """The source library's records, read for the ids a leaf names.

    The same records `tools/source-library` registers and `registered_ids` in
    the preflight reads: every `*.toml` under `src/sources/works` and
    `src/sources/corpora`, keyed by its recorded `id`, inventories excluded.
    A record is looked for first under the directory its id's second segment
    names, which is where the library keeps it, and the whole library is read
    only when it is not there: ids and paths disagree for some records.
    """

    def __init__(self, root: Path):
        self.root = root
        self.records: dict[str, dict] = {}
        self.read: set[Path] = set()
        self.complete = False

    def _scan(self, directory: Path) -> None:
        if directory in self.read or not directory.is_dir():
            return
        self.read.add(directory)
        for path in sorted(directory.rglob("*.toml")):
            fields = _read_source_fields(path)
            if fields is not None:
                self.records.setdefault(fields["id"], fields)

    def get(self, source_id: str) -> dict | None:
        if source_id in self.records:
            return self.records[source_id]
        library = self.root / "src" / "sources"
        parts = source_id.split(".")
        if len(parts) > 1:
            self._scan(library / "works" / parts[1])
        if source_id.startswith("corpus."):
            self._scan(library / "corpora")
        if source_id not in self.records and not self.complete:
            self.complete = True
            for directory in ("works", "corpora"):
                self._scan(library / directory)
        return self.records.get(source_id)

    def language(self, source_id: str) -> frozenset[str] | None:
        """The language the record's words are in, walked to its edition/work."""
        seen = set()
        current = source_id
        while current and current not in seen:
            seen.add(current)
            record = self.get(current)
            if record is None:
                return None
            if record.get("language"):
                return language_codes(record["language"])
            if record.get("languages"):
                return language_codes(record["languages"])
            kind = record.get("record_type")
            if kind == "passage":
                parent = (record.get("segment_id") or record.get("artifact_id")
                          or record.get("edition_id") or record.get("work_id"))
            elif kind == "segment":
                parent = (record.get("artifact_id") or record.get("edition_id")
                          or record.get("work_id"))
            elif kind == "artifact":
                parent = record.get("edition_id") or record.get("work_id")
            elif kind == "edition":
                parent = record.get("work_id")
            else:
                parent = (record.get("segment_id") or record.get("artifact_id")
                          or record.get("edition_id") or record.get("work_id"))
            if parent:
                current = parent
                continue
            return None
        return None


def _spanish_code(value) -> bool:
    return isinstance(value, str) and (value == "es" or value.startswith("es-"))


def rendering_problems(leaf: Path, root: Path, keys_used: set[str],
                       index: SourceIndex | None = None
                       ) -> tuple[list[str], dict[str, dict]]:
    """The renderings record held to contract 2; returns problems and records."""
    path = leaf / RENDERINGS
    if not path.is_file():
        return ([f"the leaf prints Spanish block quotations "
                 f"({', '.join(sorted(keys_used))}) and records no "
                 f"{RENDERINGS}"] if keys_used else []), {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return [f"{RENDERINGS} is not TOML: {exc}"], {}
    problems = []
    expected = {"schema": 1, "record_type": "proper-study-renderings",
                "document": leaf_document(leaf, root), "language": SPANISH}
    for field, value in expected.items():
        if data.get(field) != value:
            problems.append(f"{RENDERINGS}: {field} must be {value!r}, not "
                            f"{data.get(field)!r}")
    index = index or SourceIndex(root)
    records: dict[str, dict] = {}
    rows = data.get("renderings", [])
    if not isinstance(rows, list):
        return problems + [f"{RENDERINGS}: renderings must be an array of "
                           f"tables"], {}
    for number, row in enumerate(rows, 1):
        key = row.get("key") if isinstance(row, dict) else None
        name = f"{RENDERINGS}: rendering {key or f'#{number}'}"
        if not isinstance(row, dict):
            problems.append(f"{name} is not a table")
            continue
        if not isinstance(key, str) or not KEY.match(key):
            problems.append(f"{name}: key must be a lowercase slug")
            continue
        if key in records:
            problems.append(f"{name}: key is recorded twice")
            continue
        records[key] = row
        unknown = sorted(set(row) - RENDERING_FIELDS)
        if unknown:
            problems.append(f"{name}: unknown field(s) {', '.join(unknown)}")
        voice = row.get("voice")
        if voice not in VOICES:
            problems.append(f"{name}: voice must be one of "
                            f"{', '.join(VOICES)}, not {voice!r}")
        language = row.get("language")
        if language in ("en", "eng") or (isinstance(language, str)
                                         and language.startswith("en-")):
            problems.append(f"{name}: the printed words are English "
                            f"(language {language!r}); an es-US leaf prints "
                            f"a witness in Spanish, never an English "
                            f"translation of it")
        elif not _spanish_code(language):
            problems.append(f"{name}: language must be Spanish (\"es\"), not "
                            f"{language!r}")
        if not isinstance(row.get("locus"), str) or not row["locus"].strip():
            problems.append(f"{name}: locus must name the checked place")
        if "translator" in row and voice != "published-translation":
            problems.append(f"{name}: translator belongs only to a "
                            f"published-translation")
        source_id = row.get("source_id")
        if voice in ("published-translation", "scripture-study-text"):
            problems += _witness_problems(name, "source_id", source_id,
                                          index, spanish_witness=True)
        elif source_id is not None:
            # An own rendering need name no Spanish witness; one it does name
            # must still resolve, and must not be English.
            problems += _witness_problems(name, "source_id", source_id,
                                          index, spanish_witness=False)
        if voice == "own-rendering":
            original = row.get("original_language")
            if original in ("en", "eng"):
                problems.append(
                    f"{name}: an own rendering is made from the original "
                    f"language, never from an English translation "
                    f"(original_language {original!r})")
            elif original not in ORIGINAL_LANGUAGES:
                problems.append(f"{name}: original_language must be one of "
                                f"{', '.join(ORIGINAL_LANGUAGES)}, not "
                                f"{original!r}")
            if not isinstance(row.get("original_locus"), str) \
                    or not row["original_locus"].strip():
                problems.append(f"{name}: original_locus must name the "
                                f"place in the original")
            problems += _witness_problems(
                name, "original_source_id", row.get("original_source_id"),
                index, spanish_witness=False,
                original=original if original in ORIGINAL_LANGUAGES else None)
    return problems, records


def _witness_problems(name: str, field: str, source_id, index: SourceIndex,
                      *, spanish_witness: bool,
                      original: str | None = None) -> list[str]:
    if not isinstance(source_id, str) or not source_id:
        return [f"{name}: {field} must name a registered source-library id"]
    if index.get(source_id) is None:
        return [f"{name}: {field} {source_id} is registered nowhere in "
                f"src/sources"]
    codes = index.language(source_id)
    if codes is None or codes & {"mul", "und"}:
        return []
    if codes == {"en"}:
        return [f"{name}: {field} {source_id} is an English witness; an "
                f"es-US leaf never quotes or renders from an English "
                f"translation"]
    if spanish_witness and "es" not in codes:
        return [f"{name}: {field} {source_id} is registered in "
                f"{', '.join(sorted(codes))}, so it cannot be the Spanish "
                f"witness of the words printed; name the Spanish edition"]
    if original is not None and original not in codes:
        return [f"{name}: {field} {source_id} is registered in "
                f"{', '.join(sorted(codes))}, not in {original}"]
    return []


def label_problems(where: str, line: int, label: str | None, key: str,
                   record: dict) -> list[str]:
    if record.get("voice") != "own-rendering":
        return []
    printed = " ".join(own_prose(label or "", keep_markup=False).split())
    original = record.get("original_language")
    named = ORIGINAL_NAMES.get(original)
    if label and OWN_LABEL.search(printed) and named and re.search(
            named, printed, re.I):
        return []
    return [f"{where}:{line}: spanishwitness {key!r} prints the study's own "
            f"rendering under the label {printed!r}, which does not say so; "
            f"label it as the study's own Spanish rendering from the "
            f"original, e.g. \"traducción propia del "
            f"{({'la': 'latín', 'grc': 'griego', 'hbo': 'hebreo', 'arc': 'arameo', 'syc': 'siríaco'}).get(original, 'latín')}\""]


@lru_cache(maxsize=None)
def termbase(root: Path) -> dict:
    return tomllib.loads((root / TERMBASE).read_text(encoding="utf-8"))
