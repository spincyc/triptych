# Discursive Articles

This profile governs essays under `src/<provider>/articles/faith/`,
`src/<provider>/articles/canon-law/`, and `src/<provider>/articles/scripture/`
— the last under the Scriptural studies section below. Use a dedicated profile instead when the work is a
repeatable liturgical, historical, devotional, biographical, or theological
reference. A mixed article names its primary profile and applies each additional
profile only to the claims in its field.

Declare the leaf's document type and its ordered, role-bearing sections in
`publication.toml` under [document schemas](document-schemas.md). That contract
preserves the article's free argumentative form and canonical sources.

## Governing priorities

1. Make the governing question or claim identifiable from the argument and scope
   record, without requiring an opening thesis statement, and identify whether
   faith, theology, canon law, or a deliberate combination governs the argument.
2. Distinguish received authority, historical evidence, interpretation, and
   project synthesis at every consequential claim.
3. Begin the body with substantive argumentative pressure in the work's natural
   epistemic order; do not inherit another genre's inventory or section template.
4. Verify mutable law and discipline against the competent current sources.
5. Consolidate work-wide scope, dates, jurisdiction, method, and qualifications
   in terminal apparatus without moving claim-local limits away from their claims.

Each leaf keeps `research/scope.md` and `research/source-audit.md`; add a focused
matrix or corpus record when the argument depends on a legal, historical, or
comparative inventory that prose cannot audit reliably.

In mixed work, theological reasons do not create juridic obligations, legal
permission does not settle theology or prudence, and historical practice does
not establish present law. When citing nineteenth-century manuals or pre-1962
ritual books (such as the 1879/1908 Roman Breviary, the 1889 *Manual of
Prayers*, or the 1921 *Baltimore Catechism*), verify whether the discipline
was later revised — notably St.\ Pius X's 1911 *Divino afflatu* Psalter
reform, Pope Pius XII's 1955 *Cum nostra hac aetate* suppression of octaves,
Pope St.\ Paul VI's 1967 *Indulgentiarum doctrina* indulgence reform and 1972
*Sacram unctionem infirmorum* anointing revision, and the 1983 *Code of Canon
Law* — and state historical practice in its period rather than in timeless
present tense.

## Voice and argumentative movement

An article may let its governing claim emerge progressively when stating it at
the outset would preempt the inquiry. Preserve epistemic order: do not name a
cause, category, or conclusion before the relevant argument or received source
has warranted it, and do not present a revealed claim as though it were the
result of a philosophical ascent.

Openings and section seams should derive their force from a real tension in the
subject, evidence, or argument. Do not manufacture suspense with doctrinally
foreclosed questions, assign a reaction or simplistic objection to the reader,
announce what the next passage will prove, or substitute generic uplift for
intellectual stakes. Retain a question when it is genuinely live at that point;
otherwise state the pressure directly and let the next claim answer it.

A conversational article addresses the reader at equal altitude. Concrete
examples, images, and changes of pace should perform analytical work rather than
simulate intimacy or reduce a serious position to a teaching prompt. Each
section should begin and end with enough argumentative consequence to sustain
the reader's attention without repeating the title or previewing the next
heading.

## Faith and theology

Classify important claims as Scripture and exegesis; dogma or other definitive
teaching; authoritative non-definitive teaching; liturgical, patristic,
conciliar, or saintly witness; common or school theology; disputed opinion or
prudential judgment; and source-grounded or exploratory project synthesis.
Exact magisterial document and locus, genre, addressee, development, and material
qualification control. Patristic breadth can show reception but is not a
mechanical authority count. Do not turn one theologian's view into “the Church
teaches,” or attribute exploratory synthesis to a source.

The voice rules in `guidance/editorial.md`, "Speaking from within the
tradition", govern every faith and theology article. Under them, the
counterarguments the profile gate requires to be treated fairly are genuine
disagreements among Catholic witnesses and difficulties the reader actually
brings. They are not a skeptic's case assembled in order to answer it.
Authority grading belongs in a compact clause or a terminal graded appendix,
not in the argument's governing question.

## Scriptural studies

A study under `articles/scripture/` takes one passage, or one claim about
one passage, and works it to the bottom. It is not a commentary on a book
and not a survey of a theme: its unit is small enough that every witness
bearing on it can actually be read, and the study is finished when they
have been.

Such a study usually exists because something is claimed about the
passage that is not obvious from an English reading — an internal
chronology that resists the received picture, a word doing more work than
a translation shows, an inference everyone repeats whose source nobody
has checked. Name that claim in the opening and treat it as the thing
under test. A study that sets out to defend a claim has already stopped
being one.

Work the original language, the Septuagint and the Vulgate where they
bear, and the reception in both the Jewish and the Christian traditions
where both are relevant — reading each witness at its own locus, never
through a quotation in a later author. Summarizing a commentator's reading
from a catalog-only metadata record (`edition.toml`) without inspecting the
text at its locus does not satisfy this requirement; either inspect a
witness at the locus or keep the study bounded to witnesses actually read.
Preserve disagreement among them
instead of harmonizing it. Report material negative results as findings:
that the Fathers did not notice a difficulty, or that a widely repeated
claim has no source behind it, is worth more to a reader than another
paragraph of agreement.

Where a popular claim about the passage turns out to be unattested, say
so plainly, show what was searched, and trace where the claim appears to
have come from. Retiring a false reading is a service; doing it without
evidence is merely a different error.

Quote English scripture from a registered public-domain witness, never
from a translation under copyright and never from one composed for the
occasion. A gloss on a Hebrew or Greek word gives the word's sense in the
sentence and is not passed off as a published translation; it carries no
"(gloss: …)" label (`guidance/editorial.md`, "Write to the reader with
gravity and wonder").

## Canon law

The controlling text is the official law, not a commentary, FAQ, practice note,
or unofficial translation. Verify promulgation, effective date, amendments,
authentic interpretations, complementary norms, and material particular,
special, or proper law. Keep codes, jurisdictions, and historical periods
separate.

Distinguish text from interpretation; validity from liceity; obligation from
permission or recommendation; legislation from administrative or judicial acts;
the ordinary rule from privilege, indult, dispensation, derogation, or exception;
and general study from advice on a case. Do not generalize one territory's policy
or apply Latin law to an Eastern Catholic without establishing applicability.
Rights, penalties, marriage status, sacramental access, office, litigation, and
imminent deadlines require a prominent referral to the competent authority or a
qualified canonist with the complete facts.

## Reader order and terminal apparatus

After title and contents, begin the argument. Put timelines, evidence keys,
edition manifests, corpus rules, and current-law matrices in appendices unless
one carries the argument itself. Integrate corrections to popular claims where
the relevant evidence is discussed.

End the argument with a `Scope, Method, and Qualifications` appendix, then
references and terminal generation metadata. The appendix records reader,
question and claim boundary, included and excluded material, terminology,
period, geography, source hierarchy, method, limitations, and review state. For
canon-law work it contains `Legal Scope and Currentness`: governing code or body
of law and edition, authoritative language and identified translation,
jurisdiction and persons, universal/particular/proper-law boundary, material
facts assumed, amendments checked, and as-of date. A compact title identity line
may name the controlling law, jurisdiction, and as-of date when omission would
make the conclusions unsafe; a local exception or uncertainty stays with the
conclusion it changes.

The [`article-v1` document type](document-schemas.md#document-types) writes
this skeleton -- title page, contents, endnotes, appendices and closing
metadata -- and a Four Last Things essay takes `four-last-things-v1`; a leaf
declares its title-page fields and section lists rather than writing
`main.tex`.

## Profile gate

The thesis must be answered from exact, fit-for-purpose sources; serious
counterarguments and uncertainties must receive fair treatment; theological and
legal authority levels must remain distinct; and every legal conclusion must be
reproducible from the identified law, jurisdiction, facts, and date. Apply the
universal Catholic-voice, plain-prose, pedagogy, and blind-reader cold-review
standards in `guidance/editorial.md` across the entire article, including
textbooks, scope appendices, and references.
