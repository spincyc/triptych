"""Refuse reader-facing prose whose subject is the guide rather than a source.

`guidance/editorial.md` states the test in one sentence: "When a sentence is
doubtful, look at its grammatical subject. A qualifying sentence is legitimate
when its subject is a source, a text, a witness, or a fact ... The same
sentence is the defect when its subject is the guide, the reading, or an
evidence class."  The same file's "State the finding, not the process that
produced it" adds that naming the discipline is itself the defect: prose
saying that a difference was retained rather than silently harmonised, that a
negative result is bounded and correctable, or that a reading is documented
reception, is narrating compliance where it should simply be compliant.

That is linter work, and until now it was not being done by a linter.  One
production run of a 1962 proper guide spent its whole evaluation budget on it:
three successive max-effort AI evaluations of the same leaf found roughly 96
instances, then about 10, then 22, each pass repairing the ones it had named
and the next finding a fresh subset of the same habit.  A five-lane evaluation
is the wrong instrument for a defect that has a fixed vocabulary.

The screen favours precision far above recall, and for the reason the Latin
body screen beside it gives: a refused leaf costs one rewrite, and a wrongly
refused sentence costs evidence, because the worker acting on the refusal
deletes the clause.  Every rule here therefore fires on a *form*, never on a
topic, and four things the guidance protects are cut out of the text before
any rule runs:

- the terminal `Appendix: Scope and Qualifications` and `References`, which
  are qualification by design;
- the page-2 sheet, whose explanatory row is *required* to carry the modern
  critical horizon;
- the exploratory notice of `The Propers: Interpretive Possibilities`, and
  every proposal field whose name says it is the strongest-limit field, in
  each of the three ways the profile lets that field be headed;
- LaTeX comments, which no reader sees.

## What a first cold review broke, and what it cost

The subject test was not one.  It read one word either side of the work's
name, so `<noun> this repository <finite verb>` passed it -- which is a
*relative clause*, not a sentence.  The prose that reaches is exactly the
prose this screen exists to protect: "No Collect, Secret or Postcommunion of
any of the fifteen 1962 identities this repository has collated ... asks for
food" is a bounded negative result whose denominator sits in the clause the
screen pointed at, and "printed in the Pustet Missal of Ratisbon, 1862, which
this repository tracks as public-domain text" is the 17 U.S.C. \u00a7103(b)
rights basis for printing the Latin at all.  A worker told either is a defect
deletes it, and the first sentence becomes a false universal about the Missal
while the second loses the ground of its own lawfulness.

So the name must now *begin a clause* -- start of file, after `.` `;` `:` `?`
`!` or an em dash, after a paragraph break, or after a coordinating
conjunction -- before any rule that claims to find a subject fires, and the
same guard was put on the library, the guide's-own-apparatus and page-N rules,
which had none at all.

Four more rules went in the same pass, and the reason is the same one: they
fired on subject matter rather than on form, in a library that has that
subject matter.  `digests?` refuses "The \\work{Digest} of Justinian treats the
same question" and "Isidore's Book V is a compressed digest of late Roman
jurisprudence", both of which stand in this corpus now.  `no leaf` refuses
"The fig tree bore no leaf" and "No leaf of the Ottobonianus carries the
rubric".  `(this|the) (sweep|revision|pipeline|workflow)` refuses "The
revision of 1568 removed the sequence".  Between them the two carried one
locus in twelve leaves -- `no leaf` had it and the other four words had
nothing.  `earlier (form|draft|version) of this` refuses
"An earlier form of this antiphon stands in the Ottobonianus margin", and now
has to reach the work's own name.  `page N's` was kept and put under the
clause test instead, a page of a source having a possessive too.

Recall was spent to buy all of it, and the trade is the one
`guidance/editorial.md` asks for: this screen "reports a sentence to rewrite,
never a sentence to delete".

What the rules deliberately do NOT catch is written into the tests beside
them.  A bounded negative result whose subject is the source or the extent
actually searched is legitimate and stays; so does a claim-local evidence
state, a source's own status, a claim-local rights basis, and every sentence
that names the repository anywhere but in its own subject position -- "of the
fifteen formularies collated in this repository" states a denominator, and a
rule that refused it would invite a worker to delete the denominator.
"""

from __future__ import annotations

import re

import _qualified_public_domain as qualified

# --- Cutting the text down to what a reader actually reads -----------------

# What stands where *content* was cut out, as against markup. It is not
# whitespace and no rule may cross it. A rule's literal spaces are `\s+`,
# because the defect crosses line ends constantly; when a cut region was
# spaces too, the words on either side of it joined and the screen reported
# phrases that are not in the file -- "It follows the
# \texttt{research/scope.md} workflow of Augustine" was refused for "the
# workflow". Newlines survive inside a cut region so that a reported line is
# still the line the editor shows.
GAP = "\x00"

# A `%` opens a comment when an EVEN number of backslashes precedes it: `\%`
# is a printed percent sign and `\\%` is a comment after a line break. The
# earlier one-character lookbehind read the second as an escape and screened
# a comment as reader-facing prose.
COMMENT = re.compile(r"(?<!\\)((?:\\\\)*)%[^\n]*")
# Any macro call that stands at the start of a line, which is where a heading
# stands. `\section*{...}` is the ordinary form, but one published leaf heads
# its appendix `\section{...}` with no star and a leaf-local `\newcommand`
# alias would be a third form; six of the twenty published propers already
# alias an *environment*, so this is not hypothetical. A heading missed here
# is a protected region screened, which is the opposite of the rule.
LINE_MACRO = re.compile(r"(?m)^[ \t]*\\[A-Za-z@]+\*?[ \t]*(?=\{)")
# `\section` only: a `\subsection*` inside the terminal appendix is part of
# the appendix, and reading it as a boundary ends the protected region at the
# appendix's first sub-heading and screens the rest of it.
SECTIONING = re.compile(r"\\section\*?\Z")
# The three sections the guidance exempts wholesale. `References` and the
# terminal appendix are qualification by design; the page-2 sheet is where the
# profile *requires* the principal modern critical horizon to stand, and the
# lane that found the 22 loci rested none of them on it.
#
# The homily's terminal note is the fourth, and was added on 2026-10-16 with
# the rules on the editor's synthesis. It is the homily's terminal apparatus
# (`guidance/liturgy/propers/manifest.md`: "each homily
# terminal-apparatus component exactly once after it"), which every published
# homily heads "Note on Sources and Delivery" or "Source and delivery note"
# and whose leaves describe it as "everything the speech itself must not
# carry" -- the relation to the studies' readings, and that the reading of
# the whole formulary is the editor's, among it. That is where the guidance
# sends such a statement, so the screen must not refuse it there.
EXEMPT_SECTION = re.compile(
    r"\A(?:References|Appendix\b.*|Scriptural Date and Location"
    r"|Note on Sources and Delivery|Source and [Dd]elivery [Nn]ote)\Z")
# The same sections in a Spanish (es-US) leaf, as lane P heads them: the
# reference list, the scope appendix and the dates appendix, the generated
# chronology page and its evidence subsection, and the homily's note. Read
# only for an es-US leaf, beside the English names, which such a leaf must not
# print and `english-leakage` refuses if it does.
SPANISH = "es-US"
SPANISH_EXEMPT_SECTION = re.compile(
    r"\A(?:Referencias|Ap[\u00e9e]ndice\b.*"
    r"|Fecha y lugar de los textos b[\u00edi]blicos|Fundamento de cada fecha"
    r"|Nota sobre (?:las )?fuentes\b.*)\Z")
INTERPRETIVE = "The Propers: Interpretive Possibilities"
SPANISH_INTERPRETIVE = re.compile(
    r"\A(?:Los propios:\s*posibilidades interpretativas"
    r"|Posibilidades interpretativas\b.*"
    r"|Propuestas? (?:interpretativas?|editorial(?:es)?)\b.*)\Z",
    re.I,
)
PROPOSAL = re.compile(r"\\begin\{proposal\}")
PFIELD = re.compile(r"\\pfield\{([^{}]*)\}\s*\{")
# The profile's fifth field, in every heading it allows: "end with the
# strongest material limit, alternative, or disconfirming condition". A field
# of the author's own devising is not inside that carve-out, which is exactly
# how the one defect in a proposal survived four sweeps; but a proposal that
# heads the field `Disconfirming condition` is inside it, and reading only
# `limit` stripped the carve-out from that proposal.
LIMIT_FIELD = re.compile(r"\b(?:limits?|alternatives?|disconfirming)\b", re.I)
SPANISH_LIMIT_FIELD = re.compile(
    r"\b(?:l[ií]mites?|alternativas?|refutaci[oó]n|condici[oó]n\s+refutadora"
    r"|condici[oó]n\s+desconfirmadora|desconfirmaci[oó]n"
    r"|propuesta\s+editorial)\b",
    re.I,
)
# Arguments that are typeset as machine text or are not typeset at all. A
# `\texttt{research/scope.md}` is a path the profile tells the guide to print;
# it is not the guide taking itself as a subject.
OPAQUE = re.compile(
    r"\\(?:texttt|nolinkurl|url|href|label|ref|pageref|input|include"
    r"|hypersetup|cue|properrefs|wlocus|sourceurl)\s*\{")


def _cut(text: str, start: int, stop: int) -> str:
    """Replace a span's content with `GAP`, keeping newlines and offsets.

    Offsets have to survive so that a match can still be reported at the line
    the author has to open, and so that a quotation can be read back out of
    the source rather than out of the masked text. Newlines have to survive so
    that the line numbers are the ones the editor shows.
    """
    span = text[start:stop]
    return (text[:start]
            + "".join(GAP if ch != "\n" else ch for ch in span)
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


def _uncomment(text: str) -> str:
    """Every LaTeX comment cut out, the escaping counted and not guessed."""
    return COMMENT.sub(
        lambda hit: hit.group(1) + GAP * (len(hit.group(0))
                                          - len(hit.group(1))),
        text)


def _plain(text: str) -> str:
    """A heading's argument reduced to the words it prints."""
    text = re.sub(r"\\[A-Za-z@]+", " ", text)
    return " ".join(text.replace("{", " ").replace("}", " ").split())


def _exempt_name(name: str, language: str | None = None) -> bool:
    return bool(EXEMPT_SECTION.match(name) or (
        language == SPANISH and SPANISH_EXEMPT_SECTION.match(name)))


def _is_interpretive(name: str, language: str | None = None) -> bool:
    return name == INTERPRETIVE or (
        language == SPANISH and bool(SPANISH_INTERPRETIVE.match(name)))


def _heads(text: str, language: str | None = None) -> list[tuple[int, str]]:
    """Every section heading, including one written through an alias.

    A sectioning command counts wherever it stands at the start of a line,
    starred or not. Any other line-initial macro counts only when its whole
    argument is one of the protected names and nothing follows it on the line
    -- which is a heading and not a `\\textbf{References}` inside a sentence.
    """
    found: list[tuple[int, str]] = []
    for hit in LINE_MACRO.finditer(text):
        opening = hit.end()
        stop = _closing(text, opening)
        name = _plain(text[opening + 1:stop - 1])
        if SECTIONING.search(hit.group(0).strip()):
            found.append((hit.start(), name))
        elif (_exempt_name(name, language) or _is_interpretive(name, language)) and \
                not text[stop:].split("\n", 1)[0].strip():
            found.append((hit.start(), name))
    return found


def exempt(text: str, language: str | None = None
           ) -> tuple[str, list[tuple[int, str]]]:
    """The file with every protected region cut out, and what went unread.

    Markup survives this pass: the run-in label rule reads `\\textbf{...}`,
    which the next pass removes.

    The second half of the return is the regions no rule could be run over,
    reported rather than silently dropped. Six of twelve leaves write their
    interpretive section with no `\\pfield` at all, and nothing else marks
    where the protected exploratory notice ends and the proposals begin; the
    section is therefore cut, and a check that said nothing about it would let
    half the corpus's discovery section be screened by neither this nor
    `proposal-fields`, with dropping the markup a legal way to silence both.
    """
    text = _uncomment(text)
    unread: list[tuple[int, str]] = []
    heads = _heads(text, language)
    for index, (at, name) in enumerate(heads):
        stop = heads[index + 1][0] if index + 1 < len(heads) else len(text)
        if _exempt_name(name, language):
            text = _cut(text, at, stop)
        elif _is_interpretive(name, language):
            if not PFIELD.search(text, at, stop):
                unread.append((at, name))
                text = _cut(text, at, stop)
                continue
            first = PROPOSAL.search(text, at, stop)
            text = _cut(text, at, first.start() if first else stop)
    for hit in list(PFIELD.finditer(text)):
        field_name = hit.group(1)
        if LIMIT_FIELD.search(field_name) or (
                language == SPANISH and SPANISH_LIMIT_FIELD.search(field_name)):
            text = _cut(text, hit.start(), _closing(text, hit.end() - 1))
    return text, unread


def prose(text: str) -> str:
    """The exempted text reduced to the words, with every offset preserved.

    Markup goes to spaces, because the words on either side of a `\\textbf{`
    are adjacent on the page. Content goes to `GAP`, because the words on
    either side of a dropped `\\texttt{research/scope.md}` are not.
    """
    while True:
        hit = OPAQUE.search(text)
        if not hit:
            break
        text = _cut(text, hit.start(), _closing(text, hit.end() - 1))
    text = re.sub(r"\\[A-Za-z@]+", lambda m: " " * len(m.group(0)), text)
    text = re.sub(r"\\.", "  ", text)
    return text.replace("{", " ").replace("}", " ")


# --- The rules -------------------------------------------------------------

def _pattern(body: str) -> re.Pattern:
    """A rule, with every space made whitespace-tolerant.

    The defect crosses line ends constantly -- "a count over those records and
    not over the\\n\\work{Missale Romanum}" is one sentence in two lines -- and
    a line-at-a-time reader finds about half of it. `GAP` is not whitespace,
    so this tolerance cannot carry a rule across something that was cut.
    """
    return re.compile(body.replace(" ", r"\s+"), re.I)


# The work itself, in every name the leaves give it.
SELF = r"(?:guide|project|repository|document|leaf|publication)"
# A finite verb after the work's name is what makes the work the subject.
# Without this test "the reading undecim controls this publication" -- where
# the work is the object -- is refused, and it is ordinary correct prose.
FOLLOWS_A_SUBJECT = _pattern(
    r"(?:says|said|prints|printed|states|stated|reports|reported|treats"
    r"|treated|holds|held|tracks|tracked|registers|registered|carries"
    r"|carried|quotes|quoted|adopts|adopted|has|have|had|is|was|are|were"
    r"|makes|made|gives|gave|does|did|uses|used|reads|reaches|reached|takes"
    r"|took|calls|called|names|named|follows|followed|rests|rested|asserts"
    r"|asserted|claims|claimed|declines|declined|prefers|preferred|omits"
    r"|omitted|leaves|left|supplies|supplied|composed|translated|adapted"
    r"|paraphrased|collated|met|would|will|may|might|can|could|must|should"
    r"|shall|never|itself)\b")
WORK_NAMED = _pattern(rf"\b(?:this|the) {SELF}\b")
# What can stand immediately before a clause's first word. A coordinating
# conjunction opens a second main clause; a relative pronoun, a preposition
# and a bare noun do not, and those are the three that carried the false
# positives.
CLAUSE_OPENER = re.compile(r"\b(?:and|but|or|nor|yet|so)\Z", re.I)
# Spanish coordinating conjunctions, and the inverted marks that open a
# Spanish question or exclamation before its first word.
SPANISH_CLAUSE_OPENER = re.compile(r"\b(?:y|e|pero|o|u|ni|mas|sino)\Z", re.I)
SPANISH_OPENING_MARKS = "\u00bf\u00a1"
CLAUSE_ENDING = ".;:!?"
# A sentence in this corpus ends inside its quotation marks as often as
# outside them -- ``they print ``Pseudo-Chrys.'' The guide names the source
# that way'' -- and a closing `''` read as an ordinary word ends the sentence
# test one character early.
CLOSERS = "'’\"”»)]}"
PARAGRAPH_BREAK = re.compile(r"\n[ \t\r]*\n[ \t\r\n]*\Z")


def begins_a_clause(text: str, start: int, spanish: bool = False) -> bool:
    """Whether what stands at `start` opens a clause of its own.

    This is the whole difference between a sentence subject and the subject of
    a relative clause, and the difference between a screen that protects a
    denominator and one that deletes it. "No Collect ... of any of the fifteen
    1962 identities this repository has collated" and "the Pustet Missal of
    1862, which this repository tracks as public-domain text" both put a
    finite verb after the work's name; in neither is the work the subject of
    the sentence, and in both the clause carries something -- the denominator
    of a negative result, the rights basis for printing the Latin -- that the
    sentence cannot lose.

    A `GAP` before the name is content this screen could not read, so it is
    not a clause boundary either.
    """
    head = text[:start].rstrip(" \t\r")
    if spanish:
        head = head.rstrip(SPANISH_OPENING_MARKS).rstrip(" \t\r")
    if not head:
        return True
    if head.endswith("\n"):
        if PARAGRAPH_BREAK.search(head):
            return True
        head = head.rstrip(" \t\r\n")
        if not head:
            return True
    closed = head.rstrip(CLOSERS)
    if head.endswith("---") or (closed and closed[-1] in CLAUSE_ENDING):
        return True
    return bool((SPANISH_CLAUSE_OPENER if spanish else CLAUSE_OPENER)
                .search(head))


# The work as the subject of a Spanish sentence: "Este estudio sostiene",
# "La guía no afirma". The same two tests as the English rule -- the name opens
# a clause and a finite verb follows it -- so that "En este estudio se lee" and
# "el texto que este estudio cita" are left alone. This is the one house-voice
# rule an es-US leaf is screened by in Spanish: the others name English forms,
# and the register they guard in Spanish is judged by the reviewer.
SPANISH_SELF = (r"(?:estudio|gu[\u00edi]a|documento|publicaci[\u00f3o]n"
                r"|repositorio|proyecto)")
SPANISH_WORK_NAMED = _pattern(rf"\b(?:este|esta|el|la) {SPANISH_SELF}\b")
SPANISH_FOLLOWS_A_SUBJECT = _pattern(
    r"(?:dice|dijo|afirma|afirm\u00f3|imprime|recoge|registra|presenta"
    r"|sostiene|trata|cita|usa|utiliza|adopta|sigue|propone|ofrece|lee|toma"
    r"|llama|nombra|omite|prefiere|deja|declina|da|hace|es|fue|era|ha|hab\u00eda"
    r"|tiene|tuvo|puede|podr\u00eda|debe|deber\u00eda|quiere|no|nunca|se"
    r"|reconoce|se\u00f1ala|subraya|observa|muestra|explica|considera"
    r"|entiende|interpreta|examina|analiza|estudia|re\u00fane|compara|expone"
    r"|busca|intenta|pretende|evita|mantiene|conserva|sit\u00faa|coloca"
    r"|reproduce|traduce|parafrasea|compone|ser\u00e1|seguir\u00e1"
    r"|presentar\u00e1|mostrar\u00e1|ofrecer\u00e1|lleva|carga|defiende"
    r"|concluye|asume|declara|insiste|niega|rechaza)\b")

# Every rule, and whether it claims to have found a *subject*. A rule that
# does is run only where its words begin a clause; `guidance/editorial.md`
# tests the grammatical subject of the sentence, and nothing weaker is that
# test.
RULES: tuple[tuple[str, re.Pattern, bool], ...] = (
    # `guidance/liturgy/roman-1962-propers.md`, Appendix: Scope and
    # Qualifications: "Leave retrieval mechanics, checksums, query detail,
    # discarded leads, and operational audit in those records." Whether a
    # file's bytes matched a registered digest changes the truth of no claim
    # about a witness; the reading either is or is not what the page carries.
    #
    # `digests?` stood here and is gone: this is a corpus that cites the
    # \work{Digest} of Justinian and writes "Isidore's Book V is a compressed
    # digest of late Roman jurisprudence", both of which it refused.
    ("retrieval mechanics stand in the body",
     _pattern(r"\bhash(?:es|ed|ing)?\b|\bhash-[a-z]+|\bchecksums?\b"), False),
    # The work as possessor of a claim-making act: "this guide's collation",
    # "this guide's own collation", "the leaf's source bindings".
    ("the work possesses the finding",
     _pattern(rf"\b(?:this|the) {SELF}['\u2019]s\b"), False),
    # The production pipeline named to a reader who cannot know what it is.
    # `provider` fires only in the possessive, where it can only be the
    # repository's own word for `src/<provider>/`: a guide is free to call God
    # the provider of every good thing, and this is a theological corpus.
    # `earlier form of this` now has to reach the work's own name, or it
    # refuses "An earlier form of this antiphon stands in the Ottobonianus
    # margin"; `no leaf` and `(this|the) (sweep|revision|pipeline|workflow)`
    # are gone, the first because "The fig tree bore no leaf" and a codex's
    # leaf are both ordinary here and the second because "The revision of
    # 1568 removed the sequence" is the plainest possible sentence about a
    # missal. Between them they were carrying one locus in twelve leaves.
    ("the production pipeline is named",
     _pattern(r"\bproviders?['\u2019]s\b"
              r"|\b(?:this|the|no|any|one) lanes?\b"
              rf"|\bearlier (?:form|draft|version|state) of this {SELF}\b"),
     False),
    # The source library as subject: "the library's sole registered
    # treatment". Written so that the Library of Congress, which a gallery
    # entry cites, is left alone -- and now so that "the one medieval preacher
    # the library registers on this Epistle expounds it beside a different
    # Gospel", where the subject is the preacher and the clause states the
    # extent searched, is left alone too.
    ("the source library is the subject",
     _pattern(r"\bthe library(?:['\u2019]s|"
              r" (?:registers|holds|carries|has|registered|catalogues))\b"),
     True),
    # The guide's own pages and apparatus as subject: "page 1's allegorical
    # row prints", "the page-2 dossier reports", "the terminal appendix
    # states", "the entry's value is". Under the clause test, because a page
    # can be a source's page, an entry can be a catalogue's entry, and a
    # cross-reference to the appendix from inside a sentence is not a subject.
    ("the guide's own apparatus is the subject",
     _pattern(r"\bpage[~ ]?\d+['\u2019]s\b"
              r"|\bthe page-\d+ (?:dossier|sheet|row)\b"
              r"|\bthe terminal appendix\b"
              r"|\bAppendix: Scope and Qualifications\b"
              r"|\bthe (?:gallery|entry)['\u2019]s\b"), True),
    # A meta-label on the guide's own count, in the sentence that gives the
    # denominator anyway: "a statement about fifteen collated formularies and
    # not about the Missal", "a count over those records and not over the
    # Missale Romanum".
    ("the count is labelled instead of stated",
     _pattern(r"\bnot (?:about|over) the Missal"
              r"|\bis a judge?ment and not a (?:measurement|count|fact)\b"),
     False),
    # `guidance/editorial.md`: prose saying "that a difference was retained
    # rather than silently harmonised ... is narrating compliance where it
    # should simply be compliant". Only the guide's own restraint fires here:
    # a source that harmonises two Gospels, and an English that flattens a
    # Latin distinction, are facts about those texts and are left alone.
    ("the discipline is narrated instead of kept",
     _pattern(r"(?:rather than|instead of(?: being)?|without) (?:silently )?"
              r"harmoni[sz](?:ed|ing|ation)"
              r"|\bno harmoni[sz]ation\b|\badopts no harmoni"
              r"|(?:is|are|was|were|nor) not flattened"
              r"|\bnot flattened into\b|\brather than flattened\b"
              r"|\bbounded and correctable\b"
              r"|\b(?:negatives?|absences?|counts?) (?:is|are) bounded\b"
              r"|\bas documented reception\b"
              r"|\b(?:bounds|qualifications|caveats|limits) travels? with\b"
              r"|\bnone is asserted\b|\bis not asserted here\b"), False),
    # The evidence-class disclaimer that trails a claim already attributed:
    # "is cited for the compilation and never as a vote", "reported as his
    # opinion and never as a fact". The reporting verb is required, so that
    # "the letters stand before the section numbers and not as part of them"
    # -- a statement about a printed page -- is not touched.
    ("the evidence class is disclaimed after the claim",
     _pattern(r"\b(?:reported|cited|attributed|treated|restated|published"
              r"|stands|stand|stood)\b[^.]{0,60}?"
              r"\bnever (?:as|restated as|treated as)\b"), False),
    # The rules below were added on 2026-10-16 for STU-001 of proper-study
    # run 4d16b5e19d25dad9, whose expansive study passed this screen with
    # about forty-five sentences narrating its own caution. They hold the same
    # line as everything above -- the form, never the topic -- and the line is
    # drawn from three sentences of the guidance: the subject test of
    # `guidance/editorial.md` ("The same sentence is the defect when its
    # subject is the guide, the reading, or an evidence class"), its list of
    # what belongs in the terminal apparatus and not the body ("method, search
    # bounds, evidence classes, corpora checked, negative results, and the
    # reasoning that produced an editorial judgement"), and
    # `guidance/liturgy/propers-three-documents.md`: "`research/
    # interpretations.md` labels cross-element connections as editorial
    # synthesis ... Reader-facing prose does not disclaim a compiler's
    # intention".
    #
    # The editor's synthesis labelled in the body: "the join is the
    # editor's", "that link to the coin is the editor's", "by the editor's
    # own joining". The label belongs to `research/interpretations.md`; the
    # body states the connection in the reading's own voice and credits each
    # Father only with what he says. Only a word for a connection fires,
    # because the corpus also prints a *source's* editor -- "The editor's
    # comment is not a second statement by Chrysostom", "printed with the
    # editor's note", "the bracketed word is the editor's" -- and those
    # are facts about an edition.
    ("the editor's synthesis is labelled in the body",
     _pattern(r"\b(?:join|joins|joining|joinings|link|links|linking"
              r"|connection|connections|relation|relations|placing|pairing"
              r"|pairings|analogy|analogies|contrast|application|synthesis"
              r"|juxtaposition|bridge|parallel|likeness|interpretation"
              r"|reading of the whole)\b[^.;:]{0,60}?\b(?:is|are|was|were"
              r"|remains|remain) (?:the|this) editor['’]s\b"
              r"|\bthe editor['’]s (?:own )?(?:join|joins|joining"
              r"|joinings|link|links|linking|verbal link|connection|placing"
              r"|pairing|analogy|contrast|application|synthesis"
              r"|juxtaposition|bridge|proposal)\b"), False),
    # The editor as the subject of the act of joining: "the editor joins
    # them". A source's editor supplies, emends, prints and defends readings
    # in this corpus ("The editor supplies Greek-catena text for a missing
    # Syriac folio"), so only the verbs of synthesis fire, and only where the
    # name opens a clause.
    ("the editor is the subject",
     _pattern(r"\bthe editor (?:joins|joined|links|linked|connects"
              r"|connected|pairs|paired|sets|set|puts|put|draws|drew"
              r"|applies|applied|brings|brought|proposes|proposed|extends"
              r"|extended|places|placed|hears|heard)\b"), True),
    # The guide's own reading as the subject of its restraint: "the
    # interpretation does not merge them", "the interpretation uses none of
    # those sentences", "the studies say so wherever an argument rests on
    # it". `interpretation` fires only before a negative or a restraint,
    # because the published concise studies say "The interpretation carries
    # Augustine's inference through the whole Mass", which is a reading
    # stated, not a reading describing itself; and only where it opens a
    # clause, so that "Jerome's interpretation does not survive in Greek" and
    # "the interpretation of Hilary" are a source's.
    ("the reading narrates its own restraint",
     _pattern(r"\b(?:the|this) (?:interpretation|reading of the whole)"
              r" (?:does|do|did) not\b"
              r"|\b(?:the|this) (?:interpretation|reading of the whole)"
              r" (?:never|makes no|claims no|claims nothing|asserts no"
              r"|draws no|builds no|builds nothing|rests nothing|uses none"
              r"|uses no|takes no|presses no|credits no|is not built"
              r"|tells its history)\b"
              r"|\bthe studies (?:say|said|note|state|mark) so\b"), True),
    # A negative result told as the search that produced it: "No commentary
    # on this prayer was found", "No source consulted for this study says".
    # The line: a negative whose verb is the search's (`found`, `located`,
    # `traced`, consulted *for this study*) narrates the process and belongs
    # with the corpora checked in the terminal apparatus; a negative whose
    # verb is the evidence's -- "No commentary on the Collect survives", "No
    # Father comments on the Collect", "None of the three orations stands in
    # the Veronense" -- states the result, and `guidance/editorial.md` says
    # to state it.
    ("a search is narrated instead of its result stated",
     _pattern(r"\bno (?:commentary|comment|commentator|witness|source"
              r"|father|exposition|sermon|homily|reading|evidence|trace"
              r"|parallel|discussion|patristic \w+|ancient \w+"
              r"|medieval \w+)\b[^.;]{0,80}?\b(?:was|were|has been"
              r"|have been|could be|can be|is) (?:found|located|traced"
              r"|identified)\b"
              r"|\b(?:consulted|read|searched|checked|examined) (?:for|by)"
              r" (?:this|the) (?:study|studies|guide)\b"), False),
    # A claim disclaimed instead of left unmade: "nothing is claimed here
    # about how it came into the Missal", "no claim is made about the
    # route", disclaimers that a text was designed. The 1962 profile: a
    # guide "that has not established a compiler's intention simply does not
    # claim one; it does not tell the reader that its observation does not
    # prove a compiler's intention". Only the agentless passive fires, in
    # which the guide is the hidden subject: "Jerome makes no claim about
    # the date" is a fact about Jerome.
    ("a claim is disclaimed instead of left unmade",
     _pattern(r"\bnothing is (?:claimed|asserted|inferred|argued|proposed)"
              r"\b|\bno claim is (?:made|advanced|offered)\b"
              r"|\b(?:is|are) not claimed here\b"
              r"|\bthat any (?:of (?:these|the|them) )?(?:\w+ ){0,2}"
              r"(?:was|were) (?:designed|chosen|intended|planned|arranged)\b"
              r"|\b(?:not|no|nothing|nor|never|without)\b[^.;]{0,80}?"
              r"(?:\bby design\b|\bcompilers?['’]s? (?:intention|intent"
              r"|design|purpose)\b|\bintention of the compilers?\b)"),
     False),
    # Production, QA, and digitization pipeline leakage found across non-proper
    # and proper reader surfaces during the 2026-11-28 Gemini corpus cold
    # review (`guidance/editorial.md`, "Use the reader's words"). Every phrase
    # here is an internal build/pipeline/QA artifact that never appears in
    # ordinary Catholic theological, historical, or liturgical prose.
    ("internal production or digitization pipeline is named",
     _pattern(r"\bPrepared with AI assistance\b"
              r"|\bwithout baked inscriptions\b"
              r"|\btext-free monochrome PNG\b"
              r"|\bnormalized to 8-bit grayscale\b"
              r"|\b(?:schema|build) checks?\b"
              r"|\bweb conversion review\b"
              r"|\bweb-edition(?:,\s*and)? print checks?\b"
              r"|\bCataloged (?:bibliographic reference|metadata records?)\b"
              r"|\braw (?:whitespace |source )?tokens\b"
              r"|\b(?:Unchecked leads|Unverified loci|unextracted GIRM)\b"
              r"|\bnot collated offline\b"
              r"|\bsecondary-2002\b"), False),
)

# A bold run-in label that counts the guide's own bounds. The profile: "A
# heading, a run-in label, or a table column that prints the discipline -- a
# retained control, a caveat field, a note that a difference was not
# harmonised -- is the defect." Only a *count* of them fires, so that a bold
# lead-in naming the appointed bounds of a psalm is left alone.
RUN_IN_LABEL = re.compile(
    r"\\textbf\{\s*(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine)\s"
    r"[^{}]{0,30}?\b(?:bounds|qualifications|caveats)\b[^{}]{0,40}\}",
    re.I)

# How far either way a quotation may reach for its sentence.
REACH = 240
QUOTED = 300
# A sentence ends at `.`, `!` or `?` followed by space and then something that
# starts a sentence. `pp.~136--138`, `Gal.\ 5:16--24` and `vol.~III` end no
# sentence, and a quotation that stopped at one of them would hand a worker
# half a clause.
SENTENCE_END = re.compile(
    r"[.!?][\"'\u2019\u201d\u00bb)\}\]]*\s+(?=[\\A-Z\u00c0-\u00dd\u201c\u00ab\u00bf\u00a1`\"])")


def _quote(source: str, start: int, stop: int) -> str:
    """The match, in the source's own words, grown to its sentence.

    Read out of the *source* and not out of the masked text, because every
    pass above preserves offsets and lengths precisely so that it can be. The
    masked text has spaces where the markup was, so a quotation taken from it
    is a string that does not occur in the file the worker has to open, cannot
    be searched for, and reads as though the screen had misquoted the leaf.
    """
    left = max(0, start - REACH)
    opening = left
    # `start + 1`, because a sentence boundary standing immediately before the
    # match ends with a lookahead at the match's own first character: cut the
    # search at `start` and that boundary can never match, and the quotation
    # silently grows a whole preceding sentence -- which is how a refusal
    # aimed at "The project claims no rights in this text" came to quote the
    # §103(b) rights clause in front of it as though that were the defect.
    for hit in SENTENCE_END.finditer(source, left,
                                     min(len(source), start + 1)):
        if hit.end() <= start:
            opening = hit.end()
    for hit in re.finditer(r"\n[ \t\r]*\n", source[left:start]):
        opening = max(opening, left + hit.end())
    closing = min(len(source), stop + REACH)
    ahead = SENTENCE_END.search(source, stop, closing)
    if ahead:
        closing = ahead.start() + len(ahead.group(0).rstrip())
    else:
        para = re.search(r"\n[ \t\r]*\n", source[stop:closing])
        if para:
            closing = stop + para.start()
    # A quotation that does not contain the words the rule saw is no use to
    # the worker holding it, so a long sentence is trimmed around the match
    # rather than from its end.
    if closing - opening > QUOTED:
        spare = QUOTED - min(stop - start, QUOTED)
        opening = max(opening, start - spare // 2)
        closing = min(closing, max(stop, opening + QUOTED))
        opening = max(0, min(opening, closing - QUOTED))
    return " ".join(source[opening:closing].split())


def _is_the_subject(text: str, hit: re.Match) -> bool:
    """Whether the work named at `hit` is the subject of its own clause.

    Two tests, and both are needed. The name must begin a clause, or the
    subject of a relative clause is read as the subject of the sentence and
    the screen refuses denominators, bounded negatives and rights bases. A
    finite verb must follow it, or "the reading undecim controls this
    publication" is refused and the work is the object of the sentence, not
    its subject.
    """
    return (begins_a_clause(text, hit.start())
            and bool(FOLLOWS_A_SUBJECT.match(text[hit.end():hit.end() + 80]
                                             .lstrip())))


def unscreened(source: str, language: str | None = None
               ) -> list[tuple[int, str]]:
    """Every region of the file no rule could be run over, with its line.

    A non-answer, said outright. `proposal-fields` beside this reports "not in
    scope" when a leaf marks no proposal, for the same reason: what a check
    cannot read it must not report as read.
    """
    marked = _uncomment(source)
    return [(marked.count("\n", 0, at) + 1, name)
            for at, name in exempt(source, language)[1]]


def house_voice(source: str, language: str | None = None
                ) -> list[tuple[int, str, str]]:
    """Every place the file speaks about itself instead of about a source.

    Returns `(line, what the rule saw, the sentence it saw it in)`, sorted by
    line. An empty list is a file whose reader-facing prose keeps a source, a
    text, a witness or a fact in the subject position throughout -- or, where
    `unscreened` names a region, a file part of which no rule was run over.
    """
    marked = exempt(source, language)[0]
    # The adopted Holy See notices require this possessive verbatim beside
    # the Latin or its translation. Protect it only within a complete notice.
    # Retain punctuation, offsets and all other prose, including quotations.
    possessive = "this project's"
    if possessive in marked:
        try:
            notices = qualified.notices()
        except qualified.AdmissionError:
            notices = ()
        for notice in notices:
            marked = marked.replace(notice, notice.replace(
                possessive, GAP * len(possessive)))
    words = prose(marked)
    found: list[tuple[int, str, str]] = []
    for label, rule, subject in RULES:
        for hit in rule.finditer(words):
            if subject and not begins_a_clause(words, hit.start()):
                continue
            found.append((hit.start(), label, _quote(source, *hit.span())))
    for hit in WORK_NAMED.finditer(words):
        if _is_the_subject(words, hit):
            found.append((hit.start(), "the work is the subject",
                          _quote(source, *hit.span())))
    if language == SPANISH:
        for hit in SPANISH_WORK_NAMED.finditer(words):
            if (begins_a_clause(words, hit.start(), spanish=True)
                    and SPANISH_FOLLOWS_A_SUBJECT.match(
                        words[hit.end():hit.end() + 80].lstrip())):
                found.append((hit.start(), "the work is the subject",
                              _quote(source, *hit.span())))
    for hit in RUN_IN_LABEL.finditer(marked):
        found.append((hit.start(), "a run-in label prints the discipline",
                      _quote(source, *hit.span())))
    seen: set[tuple[int, str]] = set()
    report = []
    for at, label, quotation in sorted(found):
        if (at, label) in seen:
            continue
        seen.add((at, label))
        report.append((words.count("\n", 0, at) + 1, label, quotation))
    return report


# --- Production facts --------------------------------------------------------
#
# How a document was made, counted, checked or timed, wherever it is printed.
# Unlike the rules above, these are read in the terminal note, the scope
# appendix and the references too: `house_voice` leaves those alone, and they
# are where such facts collect. `guidance/liturgy/propers/homily.md` sends them
# to `research/production-review.md`. Each rule is a form no source, prayer or
# commentary uses; words that liturgical prose shares with production
# (`gate`, `commit`, `registered`, `digest`, `collated`) are left out.
PRODUCTION: tuple[tuple[str, re.Pattern], ...] = (
    ("a file check is reported",
     _pattern(r"\b(?:re-?)?hash(?:es|ed|ing)?\b|\bchecksums?\b|\bSHA-?\d+\b"
              r"|\brecomputed\b|\bbyte (?:length|count)s?\b|\b\d+ ?dpi\b"
              r"|\bsumas? de verificaci\u00f3n\b|\bhuellas? digital(?:es)?\b")),
    ("a word count or a timing is reported",
     _pattern(r"\bword[- ]counts?\b|\bplain count\b"
              r"|\bwhitespace-delimited\b"
              r"|\b\d[\d,. ]*(?:--|-|\u2013)?[\d,. ]*(?:spoken |running )?words"
              r" (?:a|per) minute\b"
              r"|\b(?:\d{3,}|\d+,\d{3}) (?:spoken |running )?words\b"
              r"|\b(?:no one has|not been|never been|no delivery has been)"
              r" (?:delivered or )?timed\b|\bno one has delivered\b"
              r"|\baudible rehearsal\b"
              r"|\brecuento de palabras\b|\bpalabras (?:por|al) minuto\b"
              r"|\b(?:\d{3,}|\d+[., ]\d{3}) palabras\b|\bno cronometrad[oa]s?\b")),
    ("a production stage or role is named",
     _pattern(r"\b(?:research|registration|review|evaluation|authoring) stage\b"
              r"|\bworkflow\b|\bpreflight\b|\bindependent reviewer\b"
              r"|\bmaintainer(?:s|['\u2019]s)?\b|\belement keys?\b"
              r"|\bproduction records?\b"
              r"|\bbefore this (?:condensation|derivation)\b"
              r"|\bfor this derivation\b"
              r"|\bflujo de trabajo\b|\betapa de (?:investigaci\u00f3n"
              r"|registro|revisi\u00f3n)\b|\bmantenedor(?:a|es)?\b")),
    ("an evidence class is printed as a code",
     re.compile(r"\b(?:[Cc]lass|[Cc]lase) [A-E]\b(?!\.[ ~]?[A-Z])")),
    ("a test of the argument is reported",
     _pattern(r"\b(?:with|under|given) (?:unrelated|other|different) readings,?"
              r" (?:the|this|its) \w+ (?:does|do|would|could|will) not\b"
              r"|\b(?:argument|homily|sermon) (?:does|would|could|will)"
              r" not survive\b(?=\s*[.,;:])")),
    ("the repository or its library is named",
     _pattern(r"\b(?:the|this) (?:project['\u2019]s )?repository\b(?!['\u2019]s licen[cs]e)"
              r"|\bstanding registry\b|\bregister of authorial standing\b"
              r"|\btracked (?:transcriptions?|texts?|artifacts?|bytes)\b"
              r"|\b(?:el|este) repositorio\b")),
)
RECORD_PATH = re.compile(
    r"\b(?:research|propers)/[A-Za-z0-9_-]+\.(?:md|toml|tex|txt)\b")


def production_vocabulary(source: str) -> list[tuple[int, str, str]]:
    """Every place the file prints how it was made: `(line, rule, sentence)`."""
    marked = _uncomment(source).replace("\x00", " ")
    words = prose(marked)
    found = [(hit.start(), label, _quote(marked, *hit.span()))
             for label, rule in PRODUCTION for hit in rule.finditer(words)]
    found += [(hit.start(), "a research record is named by its path",
               _quote(marked, *hit.span()))
              for hit in RECORD_PATH.finditer(marked)]
    placed: dict[tuple[str, str], int] = {}
    for at, label, quotation in sorted(found):
        placed.setdefault((label, quotation), at)
    return [(words.count("\n", 0, at) + 1, label, quotation)
            for (label, quotation), at in placed.items()]
