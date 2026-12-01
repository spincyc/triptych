# Historical and Hagiographic Biographies

This profile governs source-first lives beneath `src/<provider>/biographies/`. They are
historical studies of persons and their ecclesial reception, not devotional
legendaries, critical editions, canonization dossiers, or general articles.

Declare the leaf's document type and its ordered, role-bearing sections in
`publication.toml` under [document schemas](document-schemas.md); the chronology
and tradition records keep their distinct canonical roles. Each life's
`main.tex` is generated from the `biography-v1`
[document type](document-schemas.md#document-types), which owns the title page,
contents, study frame and closing: a new life starts from a `[document]` table,
never from a copied entrypoint.

## Governing priorities

1. Reconstruct the life from the earliest controlled evidence before tracing
   cult, hagiography, and later reception.
2. Let a serious general reader follow one coherent life through time while
   seeing exactly what each source can establish.
3. Treat sanctity and Christian memory respectfully without turning devotional
   value, ecclesial reception, or skepticism into historical proof.
4. Search expected primary, official, critical, archaeological, and professional
   records when a consequential episode rests on a late or weak witness; record
   the remaining gap rather than filling it by inference.
5. Begin with the person and sustained life; put global chronology, geography,
   method, evidence key, currentness, and qualifications in terminal apparatus.

## Publication identity and records

Use one unnumbered lowercase subject slug and one publication, chronology, and
tradition audit per person. A shared feast, mission, controversy, friendship, or
martyrdom does not merge lives with distinct evidence. A collective biography is
permitted only when the group itself is the historical subject and one record
can represent it without flattening its members. Cross-link related lives and
state their shared history from each person's evidentiary horizon.

Each leaf keeps:

- `research/scope.md`: identity, question, reader, thesis, inclusions and
  exclusions, corpus, evidence classes, material uncertainties, rights, and
  completed and outstanding review;
- `research/source-audit.md`: consequential claims, exact sources and loci,
  witness date and genre, edition/translation status, source function and limit,
  source families searched, and consequential negative results;
- `research/chronology.md`: dated and approximate events, relative sequence,
  competing chronologies, confidence, and dates supplied only by later
  tradition; and
- `research/tradition-audit.md`: death, burial, relic, miracle, appearance,
  patronage, iconography, saying, foundation, and other memorable traditions,
  with earliest located witness, later reception, historical status, and
  responsible significance.

These records serve different functions and must not become four copies of one
bibliography.

## Evidence architecture

Classify evidence by date and genre. Plain prose is preferred; records and
compact keys may use these explained classes:

- **A** — subject-authored or autobiographical evidence, qualified by genre and
  transmission;
- **N** — contemporary or near-contemporary external witness;
- **E** — early received tradition that establishes memory, reception, cult, or
  an otherwise lost report without becoming an eyewitness;
- **L** — later hagiographic, devotional, liturgical, iconographic, or local
  tradition;
- **M** — official ecclesial reception, limited to the act's actual object;
- **K** — named modern critical reconstruction, with premises and alternatives;
  and
- **S** — source-grounded project synthesis, never attributed to a source.

“Primary” does not mean contemporary, eyewitness, neutral, or certain. An
autobiography includes self-presentation; a hostile witness may distort motive;
a panegyric arranges memory for praise; a late life may be primary evidence for
its own age but late evidence for its subject. State a genre limit where it
changes the claim.

## Historical and hagiographic discipline

Do not silently combine witnesses separated by decades or centuries. When they
differ, name them, distinguish contradiction from selection or viewpoint, and
mark synthesis as secure, plausible, or unresolved. Hagiography is evidence of
memory, sanctity, imitation, cult, and theology, but it does not backdate itself.

In particular:

- do not treat a shared motif as independent corroboration or a feast,
  canonization, basilica, patronage, or approved cult as proof of every episode;
- do not let archaeological compatibility authenticate a person's tomb, relic,
  house, prison, or artifact, or let an incomplete record become disproof;
- move a late, transferred, anachronistic, or unsupported vivid story from the
  historical narrative to tradition history with its actual status; and
- narrate miracles according to the source class without inventing a natural
  explanation or certifying supernatural causation on project authority.

For every expected but missing record, search the reasonably accessible
subject-authored corpus, contemporary witnesses, official acts, critical
editions, manuscript and archaeological catalogs, early reception, and current
professional scholarship appropriate to the claim. Preserve the search boundary
and negative result in the audit.

## Subject-specific controls

For biblical persons, inventory every material passage and read each book as a
distinct literary and theological witness. Do not collapse parallel Gospels,
Acts, letters, and later testimony into a hidden harmony. Distinguish narrated
event from the surviving account's date and purpose; reported speech from a
modern transcript; secure from disputed authorship; inspired portrait from a
complete modern biography; and apostolic reception from undocumented details of
martyrdom. Historical reconstruction may analyze sequence and setting without
denying the canonical text's ecclesial status or claiming false precision.

For authors, Fathers, and Doctors, treat writings by chronology, genre, audience,
revision, transmission, and exact locus. Do not construct a personality from
maxims or accept every transmitted attribution. Present controversies in
sequence, opponents fairly, changes of view explicitly, and later ecclesial
reception separately. Sanctity or the title Doctor does not make every opinion,
polemical tactic, discipline, or historical judgment irreformable; address
consequential failures and contested legacies proportionately.

Dates are claims. Use ranges, relative order, or competing chronologies instead
of false precision, and state calendar/conversion assumptions when material; a
feast does not establish a death date. Identify historical places and cautious
modern equivalents. Treat language, family, class, patronage, slavery, gender,
office, monastic form, travel, and political or institutional structures only
where biographically consequential.

Separate posthumous evidence into death or martyrdom; burial and earliest cult;
translation, identification, opening, or examination of remains; liturgical and
institutional reception; later relic claims; and iconography, patronage, legend,
and modern commemoration. Scientific or archaeological claims name authority,
date, method, and result; current relic or shrine claims require current official
verification when material. Iconography records reception, not portraiture, and
anachronistic attributes are explained as such.

## Reader order and terminal apparatus

After title and contents, give a concise governing question and enter the
subject's world and sustained chronological life. Treat writings, teaching,
mission, office, relationships, controversy, death, burial, earliest memory,
later hagiography and cult, contested traditions, and legacy as applicable; do
not force empty headings. A dedicated treatment must preserve memorable doubtful
episodes without credulity or ridicule. Conclude with sanctity, historical
significance, and unresolved questions.

Then give a terminal `Scope, Chronology, and Evidence` appendix, references, and
generation metadata. The appendix owns ordinary name forms, whole-life range,
chronology conventions and detailed table, places, ecclesial setting and states
of life, reader, question and thesis boundary, corpus, evidence key, geographic,
linguistic, ritual and jurisdictional limits, mutable status cutoff, method,
rights, and review state. Event dates remain at their events; disputed
attribution, relic status, miracle limit, and other local qualifications remain
beside the claims they govern.

## Catalog order

The biographies library groups lives in this order: Apostles, Church Fathers,
Doctors of the Church, and Early Christian Writers. Place a subject in the first
applicable group so that an Apostle who is also received as a Father, or a
Father who is also a Doctor, appears only once. Within each group, order lives
chronologically by birth or plausible birth range when known; when birth is
not recoverable, use the earliest securely dateable biographical activity.
State the convention on the library page, preserve uncertainty rather than
inventing a sorting date, and omit or mark an empty group without disturbing
the sequence.

## Maintainer production ledger

`guidance/biography-production-plan.md` is the non-reader-facing inventory of
persons encountered as sources or material authorities who are plausible
subjects for this collection. A ledger row is a research obligation, not a
publication, assignment, promise, catalog entry, or finding that the person was
correct. Do not create publication leaves or reader links for pending rows.

Include a named person when the repository uses that person as a source or
material authority and the person is an Apostle, saint, blessed, pope, Father
or Doctor of the Church, major theologian or exegete, religious founder, or a
comparably consequential ecclesial or religious-historical authority. Include
non-Catholic and non-Christian authorities when their religious teaching or
ecclesial-historical action is the reason they are used. Do not include a
person merely mentioned in narrative, a translator or modern scholar used only
for reference assistance, an anonymous or corporate author, a living local
officeholder cited only for routine administration, or a secular witness whose
religious or ecclesial significance is incidental. Borderline exclusions stay
visible in the ledger.

Deduplicate by historical person, not title, name form, office, source
namespace, or provider. Prefer the ordinary English name used by the future
biography; record aliases and every canonical `work_id` namespace that caused
inclusion. One row may therefore cover several pontifical names or source works,
but never two persons. Use only these statuses:

- `published`: at least one complete biography publication exists;
- `pending`: the person is eligible and no complete biography exists; and
- `excluded`: the encountered person was reviewed against this rule and is out
  of scope, with a short reason.

Audit after source-bearing changes by listing distinct owners beneath
`src/sources/works/`, comparing them with the ledger's canonical identities,
then searching the exhaustive publication source surfaces recorded in
`src/sources/inventories/publications-v1.toml` and
`claude-publications-v1.toml` for named personal authorities not yet
canonicalized. Review matches manually: honorific searches are discovery aids,
not proof of identity or eligibility. Update the ledger's audit date, snapshot
references, additions, and limitations. A clean comparison proves coverage of
the recorded identities and reviewed name matches, not semantic discovery of
every unnamed allusion.

## Profile gate

Every consequential episode must have an earliest located witness or an
unresolved status. The publication and all four records must agree on chronology,
tradition, rights, and maturity; historical core, reception, later tradition,
critical reconstruction, and project synthesis must remain distinguishable.
Apply the universal Catholic-voice, plain-prose, pedagogy, and blind-reader
cold-review rules in `guidance/editorial.md` (no inline apparatus/edition
clutter in narrative prose, no scolding or hagiographic sneers, and no internal
pipeline or verification-process chatter in the scope appendix or references).
Claim only the historical, theological, linguistic, archaeological, or
ecclesiastical review that a named event records.
