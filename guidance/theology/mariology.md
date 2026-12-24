# Mariological Reference Works

This profile governs repeatable Marian-prayer, Rosary, Marian-dogma, and
apparition-judgment references beneath `src/<provider>/theology/mariology/`. It
supplies a shared doctrinal core and separate genre addenda; do not merge their
templates.

Declare the leaf's document type and its ordered, role-bearing sections in
`publication.toml` under
[document schemas](../document-schemas.md). Physical synopsis-page and final-page
requirements below remain [print-export gates](../../docs/printing.md).
Each study's `main.tex` is generated from the `theology-reference-v1`
[document type](../document-schemas.md#document-types): change the leaf's
`[document]` table or `format.tex`, never the entrypoint.

A U.S. Spanish edition sits at `src/<provider>/theology/es-us/mariology/<slug>/`
under [language paths](../repository.md#language-paths) and is cataloged in
`es/library/mariology.md`. It is the same provider's study of the same subject
as its English leaf, keeps that leaf's section architecture, and may read that
leaf's research records only as leads to re-verify; it is written natively in
Spanish and never translates the English prose. It follows
[Natural, authentically Catholic Spanish prose (es-US)](../editorial.md#natural-authentically-catholic-spanish-prose-es-us),
takes every quotation from an identified Spanish witness or the original
language (`spanishwitness` backed by `research/renderings.toml`; never an
English-mediated translation), prefers Spanish or original-language primary
links and editions, and composes or translates no text for vocal prayer.
(Maintainer decision, 2026-12-14, with the first Spanish Mariology work.)

## Governing priorities

1. Preserve Christ's unique mediation and the completeness of public Revelation.
2. Distinguish dogma, authoritative teaching, liturgical reception,
   administrative judgment, theology, devotion, history, typology, and project
   synthesis.
3. Use the exact competent source and object for every status or authority claim;
   search expected official and primary records when one is missing.
4. Begin with prayer, doctrine, history, or the event actually studied.
5. Put whole-work corpus, geography, chronology, taxonomy, method, currentness,
   and qualifications in terminal apparatus while retaining claim-local limits.

## Shared doctrinal and source controls

Public Revelation is complete in Christ; private revelation cannot complete,
correct, or replace the apostolic deposit and never requires divine and Catholic
faith. Christ alone is Redeemer and mediator. Mary's cooperation is created,
graced, maternal, subordinate, participated, and wholly dependent on him. Apply
*Lumen gentium* 56 and 60–62, CCC 65–67 and 970, and the DDF's current safeguards
in *Mater Populi Fidelis* when mediation titles matter. Never make Mary an
independent source of grace, rival advocate, or restraint on a merciless Father.

Authentic devotion leads through Christ into Scripture, liturgy, sacraments,
conversion, charity, mission, and ecclesial communion. It cannot define doctrine
from alleged messages, authenticate a political program, guarantee a future
chronology or salvation, or displace pastoral, medical, legal, or safeguarding
action.

Every leaf keeps `research/scope.md` and `research/source-audit.md`. A
Marian-prayer reference also keeps `research/prayer-text-audit.md`; an
apparition study keeps `research/corpus-status.md` as its controlling inventory
and updates that record before narrative status changes. Add focused claim
audits where a prayer variant, image, cure, secret, chronology, or received
tradition cannot be governed safely by the common records alone.

Prefer Scripture; conciliar, papal, and DDF teaching; competent diocesan or
eparchial acts; official shrine or episcopal records; and critical primary
editions. Feasts, canonizations, coronations, visits, indulgences, imprimaturs,
shrines, and popular reception establish only their own form of reception. If an
expected primary or competent-authority record is absent, search the reasonably
accessible official indices, diocesan/eparchial publications and archives, Holy
See records, critical editions, contemporary documentary witnesses, and
professional scholarship; record the source families and negative result.

## Reader order and terminal apparatus

After title and contents, begin with the Rosary's form, the doctrinal economy or
first dogma, the history/judgment under study, or the first event dossier. End the
substantive synthesis with terminal `Scope, Status, and Qualifications`, any
corpus/status index or orientation timeline, references, and generation metadata.
The appendix owns question and thesis boundary, included/excluded corpus,
geography, chronological range, checked-through date, global taxonomy,
terminology, source hierarchy, method, doctrine/jurisdiction limits, unresolved
questions, rights, and review state.

A compact immediate notice may state the completeness of Revelation,
non-obligatory character of private revelation, or current controlling judgment
when reliance risk requires it. The exact object and limit of a judgment,
disputed witness, authority distinction, or message-specific qualification
remains beside that claim.

## Marian-prayer addendum

A Marian-prayer reference begins with a complete usable prayer form before its
exposition. Every vocal unit reproduces one identified received witness. The
prayer-text audit records the exact edition and locus, language, translation
status, abbreviation expansion, orthography, punctuation, variants, rights,
and collation performed. Expand an abbreviation only from the same witness or
a governing edition it expressly incorporates; never fill a gap by editorial
memory, silent modernization, conflation, or AI translation.

After the prayer, explain its scriptural and doctrinal architecture, historical
formation and reception, liturgical or devotional status, and responsible
practice. Preserve Christ's primacy and unique mediation. A Marian title,
petition, or invitation to joy is interpreted within Mary's created, graced,
maternal, and subordinate participation; the prayer is not allowed to imply an
independent source of grace or power.

Keep these categories explicit and separate:

- a liturgical antiphon or collect and a popular exercise that incorporates it;
- universal discipline, territorial approval, local custom, and historical
  practice;
- a recommended daily or seasonal rhythm and a binding obligation;
- bells, posture, clock time, communal solemnization, and other customs from
  the conditions of any current indulgence; and
- the current indulgence grant and its general norms from every superseded
  grant, measurement, and condition.

When an indulgence claim uses a vernacular prayer, verify and record the
competent ecclesiastical authority's approval of that translation; ordinary
devotional usability alone does not establish eligibility under the indulgence
discipline.

Date every mutable claim and identify the competent Roman or territorial
authority. When a seasonal substitute is paired with another prayer, give each
work its own leaf and exact witness while explaining the handoff in both; do not
make either document a fragment that is unusable on its own. Historical
development distinguishes documented textual stages from traditional
attributions and does not manufacture a single author or origin event.

Before source or HTML publication, collate every reproduced line against page
images or an official edition, verify season, time, posture, liturgical status, and
indulgence claims in current sources, test every cited historical milestone,
and record the exact rights and review state. The complete prayer, terminal
scope appendix, references, generation metadata, and final-page rights
colophon must remain readable; a print export must not create a prayer-only or
rights-only spill page.

## Rosary addendum

A comprehensive Rosary exposition begins with prayer and contemplation. It
identifies each prayer component's provenance and function; distinguishes the
historic fifteen-decade cycle, twenty-mystery expansion, and ordinary five-
decade recitation; and treats the complete cycle and each included mystery from
the biblical, Christological, Trinitarian, Marian, ecclesial, patristic,
spiritual, and moral dimensions that materially illuminate it. These are
available lenses, not a quota or repeated paragraph template.

Preserve these boundaries:

- the Rosary is a contemplative pious exercise, not liturgy or sacramental
  anamnesis;
- the Luminous Mysteries are Saint John Paul II's freely proposed enrichment,
  not a test of obedience or a correction of a defective traditional cycle;
- the Saint Dominic attribution is received devotional and papal tradition, not
  proof that the complete modern form arrived in one documented event;
- Pius V stabilized a developing inherited form; Fatima commended rather than
  originated the Rosary;
- typology differs from literal exegesis and disciplined imagination from
  recovered history; and
- mutable indulgence discipline and official judgments require current sources
  and dates.

Do not import apparition messages, promises, wound counts, speeches, or end-time
schedules into mysteries as Revelation or historical fact. Spiritual fruits are
invitations to grace-enabled conversion, not automatic effects or guarantees.

## Marian-dogma addendum

A comprehensive reference treats exactly divine motherhood, perpetual
virginity, the Immaculate Conception, and bodily Assumption as the four commonly
identified Marian dogmas. For each, establish the exact defined object and
authority before tracing Scripture in context, early substance and later
terminology, patristic and liturgical reception, controversy, scholastic
development, definition, consequences, and deliberately open questions.

Do not project final formulas word-for-word into earlier witnesses, manufacture
patristic unanimity, or make every title or authoritative doctrine a dogma.
Apocrypha and legend can show reception without supplying eyewitness history.
State a saint or Doctor's material difficulty: Thomas Aquinas did not teach the
1854 formula in its final form, and his broader principles are not a dedicated
proof of the 1950 definition.

End the substantive dogma synthesis with one page-bounded synopsis per dogma,
keeping together object, mode and authority, biblical center, principal early
witnesses, Thomistic support or limit, development hinge, doctrinal fruit,
required assent, and exclusions/open questions. The sheet may condense but not
erase historical difficulty or promote typology or opinion.

Mary's cooperation is not a fifth dogma. Do not recommend “Co-redemptrix” as a
definition; qualify “Mediatrix” and “Advocate” by Christ's unique mediation and
Mary's wholly received maternal intercession. Historical uses retain their own
date and authority.

## Apparition-judgment addendum

Never promise “all approved apparitions” without a reproducible corpus. No
identified universal master registry makes positive event judgment, witness
credibility, permission of cult, text/devotion approval, papal or liturgical
reception, and pastoral `Nihil obstat` interchangeable. The corpus record defines
search boundary, as-of date, inclusion/exclusion, taxonomy, and every status term.

The DDF norms effective 19 May 2024 ordinarily give the diocesan bishop an
investigation and proposal in dialogue with the DDF, whose approval is final.
Keep the six possible conclusions exact:

1. `Nihil obstat`;
2. `Prae oculis habeatur`;
3. `Curatur`;
4. `Sub mandato`;
5. `Prohibetur et obstruatur`; and
6. `Declaratio de non supernaturalitate`.

`Nihil obstat` permits positive pastoral reception and may recognize spiritual
fruits; it does not certify supernatural origin or oblige belief. Authorities do
not ordinarily declare supernatural origin under the current process, though the
Pope may exceptionally authorize it. Preserve legacy decisions in their exact
historical formulas and scope unless a competent later act supersedes them; do
not retroactively relabel them under the 2024 taxonomy.

Each included dossier records: stable event identity and jurisdiction; claimed
type, dates, recipients and witness corpus; authority, office, act, date,
language, locus and source; procedural regime and operative formula; exact object
judged; included/excluded events, messages, persons, translations and accretions;
later acts or restrictions; current controlling status and what it does not
establish; checked reported-message themes and cautions; and source/translation,
rights, disagreement, gap, and review status. Say “reported message” unless a
competent act establishes more. A positive act does not authenticate every
sentence, secret, cure, later appearance, translation, promise, or compilation;
a silent event needs no verbal-message template.

Any “renowned” or frequently confused appendix uses a recorded reproducible
threshold. Renown is editorial, not canonical. An approval mark must define the
exact competent acts that trigger it and cannot migrate from title, prayer,
feast, shrine, cult, pilgrimage, cure, witness, or `Nihil obstat` to the event.
Ancient and medieval traditions retain their actual category—tradition, dream,
foundation memory, or late narrative—without letting devotional reception fill
an evidentiary gap.

## Currentness and profile gate

Before publishing an apparition work, recheck DDF indices and norms, the
competent diocese/eparchy, later Holy See interventions, reversals, and
restrictions; never infer unchanged status from silence. Date mutable Rosary
discipline and current judgments, not stable doctrine artificially.

Publication and controlling records must agree exactly. Negative,
precautionary, unresolved, ambiguous, received-without-fact-judgment, positive,
legacy, and post-2024 categories remain distinct. Apply the universal
Catholic-voice, plain-prose, pedagogy, and blind-reader cold-review standards in
`guidance/editorial.md` across body chapters, scope appendices, and references.
Claim only recorded
Mariological, historical, canonical, linguistic, medical, or ecclesiastical
review.
