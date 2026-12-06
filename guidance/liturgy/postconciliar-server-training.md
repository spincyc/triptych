# Postconciliar Roman Rite Altar-Server Training Guides

This profile governs the coordinated, print-first altar-server guides for an
identified edition and territory of the postconciliar Roman Rite: a Simple Mass
child booklet, its page-matched trainer manual, and its flash-card print
companion; a Sung Parish Mass (without a Deacon) ceremonial guide and cards-only
print companion; and a Solemn Mass with a Deacon ceremonial guide and cards-only
print companion. The Simple Mass learner is approximately eight to ten years
old; the sung- and solemn-form learner is eight to fourteen. Every guide pairs
source-grounded ceremonial instruction with a uniform monochrome pictographic
notation for postures, gestures, and sanctuary movement, and organizes roles
into progressive serving tiers (Level 1 Apprentice, Level 2 Core Server,
Level 3 Senior Server and Master of Ceremonies).

The series belongs under
`src/<provider>/liturgy/roman-rite/postconciliar/<edition-locale>/reference/altar-server-guides/`.
`<edition-locale>` must name the governing Latin typical edition and approved
territorial translation (for example `2008-latin-2011-us-english`); never use
`current`, `novus-ordo`, or a bare language as the path identity. The owner root
is non-publishable; its seven leaves declare their document type and canonical
selections in `publication.toml` under
[document schemas](../document-schemas.md). Physical page matching, card
imposition, duplex, and PDF requirements remain
[print-export gates](../../docs/printing.md). Universal evidence, rights,
metadata, review, and publication rules remain in `guidance/editorial.md`;
liturgical text rights remain governed by
`guidance/liturgical-text-publication-policy.md`; ownership, paths, shared
dependencies, catalogs, and installation remain governed by
`guidance/repository.md`.

These guides are training aids. They are not official liturgical books, diocesan
or parish directives, certificates of competence, or substitutes for the
approved *Roman Missal* or parish worship aid.

## Governing priorities

1. Ground every posture, gesture, movement, object handoff, and ministerial
   boundary in the declared Latin typical edition, its General Instruction
   (*Institutio Generalis Missalis Romani*, GIRM), the *Caeremoniale
   Episcoporum* (1984), universal decrees such as *Redemptionis Sacramentum*
   (2004), and the approved adaptations of the declared conference of bishops.
2. Never import 1962 terminology, altar orientation, three-grade bows, *solita
   oscula*, double genuflections, Prayers at the Foot of the Altar, Last Gospel,
   or subdiaconal choreography into postconciliar practice.
3. Respect liturgical-text copyright strictly: never reproduce copyrighted
   vernacular translations (such as ICEL 2010 English Order of Mass responses or
   CCD Lectionary readings) or post-1929 copyrighted Latin new matter in tracked
   TeX, static data, or PDFs. Teach cues by liturgical moment, official GIRM
   function, pictographic prompt, and—only where independently collated against
   tracked pre-1931 public-domain witnesses—unchanged ancient Latin dialogues.
4. Make every walkthrough complete for its declared model roster without
   presenting one sanctuary floor plan, parish custom, or optional solemnity as
   the sole lawful arrangement.
5. Distinguish universal Roman law, approved territorial adaptations, permitted
   options, ceremonial-manual conventions, local parish customs, and ministerial
   boundaries (lay server, instituted acolyte, lector, extraordinary minister of
   Holy Communion, deacon, and priest) visibly at the point where the server
   must act.
6. Give shared cue inventories, pictographic macros, floor plans, and card data
   one authoritative owner and derive every rendering from that source.

## Series identity and form boundaries

The owner contains shared render sources and series-wide research. The Simple
Mass three-publication set and the two sung/solemn publication pairs are:

```text
altar-server-guides/
  shared/
  research/
  01-simple-mass/
  01-simple-mass-trainer-manual/
  01-simple-mass-flash-cards/
  02-sung-parish-mass/
  02-sung-parish-mass-cue-cards/
  03-solemn-mass-with-deacon/
  03-solemn-mass-with-deacon-cue-cards/
```

Each leaf has its own generated `main.tex`, `generation-metadata.tex`,
`web-edition.toml`, and `research/guide-map.md`. Every leaf's `main.tex` is
generated from a [document type](../document-schemas.md#document-types):
`server-postconciliar-booklet-v1` for the Simple Mass booklet and trainer
manual, `server-postconciliar-flash-cards-v1` for the Simple Mass flash cards,
`server-postconciliar-sung-guide-v1` for the Sung Parish Mass and Solemn Mass
with a Deacon guides, and `server-postconciliar-cue-cards-v1` for their
cards-only companions. Substantive guides keep independent generation metadata;
cards-only companions inherit provenance from their paired teaching publication
while displaying their own derived revision timestamp once.

The three Mass-form boundaries follow GIRM Chapter IV and are strict:

- **Simple Mass** (*Missa sine diacono*, weekday or ordinary parish Mass with
  one or two servers, GIRM nn. 115–170, 187–193): declares a complete
  two-server model (Book and Bell Server; Cruet and Lavabo Server) with explicit
  single-server reassignment documented in the trainer manual. Teaches postures,
  gestures, sanctuary geography, chair book service, Preparation of the Gifts,
  Lavabo, Eucharistic Prayer kneeling and optional bell cues, Communion
  reverence and optional paten service, and Concluding Rites from sacristy to
  sacristy.
- **Sung Parish Mass without a Deacon** (Sunday or festal sung Mass without a
  deacon, GIRM nn. 115–170, 187–193, 276–277): declares a complete parish server
  team (Master of Ceremonies / Senior Server, Cross Bearer, two Candle Bearers /
  Acolytes, Book Bearer, and an explicit optional Thurifer and Boat Bearer
  incense branch). Accounts for entrance and Gospel processions, freestanding
  altar preparation and incensation, Lavabo, Communion assistance, and
  ministerial boundaries with lectors and extraordinary ministers. Never assigns
  functions proper to a deacon or priest to a lay server.
- **Solemn Mass with a Deacon** (*Missa cum diacono*, GIRM nn. 171–186,
  187–193, 199–251, 276–277; *Caeremoniale Episcoporum* 1984 nn. 91–93):
  declares a complete solemn server roster (Master of Ceremonies, Thurifer, Boat
  Bearer, Cross Bearer, two Acolytes / Candle Bearers, Book Bearer, and two to
  four Torchbearers) serving alongside a Priest Celebrant and Deacon, with
  explicit concelebration notes. Maps every duty that transfers to the Deacon
  (carrying the *Evangeliarium*, requesting the Gospel blessing, incensing and
  proclaiming the Gospel, preparing the altar and chalice, incensing the
  celebrant and people, elevating the chalice at the Doxology, inviting to the
  Sign of Peace, assisting at Communion, purifying vessels, and proclaiming the
  Dismissal) so servers coordinate cleanly without usurping diaconal functions.

## Controlling edition, territory, and exclusions

Every production instance declares its exact Latin typical edition, approved
territorial English edition, conference adaptations, and as-of date. For the
United States instance (`2008-latin-2011-us-english`), the controlling primary
normative horizon is:

- *Missale Romanum*, *editio typica tertia* (2002) and *reimpressio emendata*
  (2008, *Notitiae* 44, nn. 503–504);
- *Institutio Generalis Missalis Romani* (GIRM, 2002 Latin; U.S. English third
  edition 2011 with approved U.S. adaptations, emended 2021);
- *Caeremoniale Episcoporum* (*editio typica*, 1984), especially nn. 91–93 on
  incensation mechanics;
- Congregation for Divine Worship and the Discipline of the Sacraments,
  *Redemptionis Sacramentum* (2004), especially nn. 44, 47, 93, 119, 151–156;
- USCCB *Guidelines for Altar Servers* and *Norms for the Distribution and
  Reception of Holy Communion under Both Kinds in the Dioceses of the United
  States of America*.

The core model is an ordinary, non-episcopal celebration of Mass. Mass with a
Bishop (pontifical liturgy), Holy Week and the Sacred Paschal Triduum, Funeral
Masses, Ritual Masses (Baptism, Confirmation, Matrimony, Ordination), Mass with
Exposition of the Blessed Sacrament, and Eucharistic devotions outside Mass are
excluded unless a separately titled and sourced appendix states exactly which
steps change.

## Postconciliar rubrical safeguards

Every guide must preserve these postconciliar norms visibly at the point of use:

1. **Two degrees of bow only (GIRM 275):** bow of the head (at the three Divine
   Persons named together, and at the names of Jesus, Mary, and the Saint in
   whose honor Mass is celebrated) and profound bow of the body (to the altar
   when passing or approaching without a tabernacle genuflection, at *Et
   incarnatus est* in the Creed, and before/after incensing a person or object
   other than the altar and offerings). Do not introduce a third intermediate
   "moderate" bow.
2. **Genuflection discipline (GIRM 274):** single right-knee genuflection is
   reserved to the Most Blessed Sacrament (and the Holy Cross from Good Friday
   adoration to the Easter Vigil). If the tabernacle is in the sanctuary,
   ministers genuflect only when first approaching the altar at the start of
   Mass and when departing at the end—not during Mass itself, when a profound
   bow is made to the altar. Ministers carrying the processional cross or
   candles never genuflect; they make a head bow instead.
3. **No *solita oscula*:** servers do not kiss cruets, boats, books, or the
   celebrant's hand.
4. **Freestanding altar default (GIRM 299):** floor plans and elevations model a
   freestanding altar with 360-degree circulation, separate ambo (GIRM 309),
   presidential chair (GIRM 310), and credence table, while noting lawful
   *ad orientem* or wall-altar adaptations cleanly where parishes use them.
5. **U.S. kneeling and Communion posture (GIRM 43, 160):** in the Dioceses of
   the United States, kneeling extends from after the *Sanctus* (epiclesis)
   through the Great *Amen*, and after the *Agnus Dei* unless the diocesan
   bishop determines otherwise. Before receiving Holy Communion standing, servers
   make a reverent bow of the head (GIRM 160); communicants retain the right to
   kneel.
6. **Optional bells and Communion paten (GIRM 150, 118; RS 93):** bells at the
   epiclesis and elevations are permitted according to local custom (GIRM 150)
   and must be labeled as local custom rather than universal command. The
   Communion paten is retained and commended to protect fragments (RS 93).
7. **Strict ministerial boundaries (GIRM 91, 100, 187–193; RS 119, 151–156):**
   lay altar servers are not extraordinary ministers of Holy Communion by virtue
   of serving, do not purify sacred vessels (reserved to priest, deacon, or
   instituted acolyte), and never read scriptural readings or intercessions
   assigned to the lector or deacon unless separately deputed.

## Rights-clean ritual cues and Latin/English boundary

Under `guidance/liturgical-text-publication-policy.md` §3.4, §5, and §8,
tracked TeX sources and PDFs must never reproduce copyrighted 2010/2011 ICEL
English Order of Mass texts, USCCB/CCD Lectionary readings, or post-1929
copyrighted Latin new matter (such as revised Penitential Acts, *Benedictus es*
Offertory prayers, Memorial Acclamations, Eucharistic Prayers II–IV, or 2008
new dismissals).

Instead, the shared cue bank (`shared/cue-reference.tex`) and its audit record
(`research/response-inventory.md`) organize every server cue around:

- a stable cue ID (`PC01`–`PC20`), Mass stage, audible or visual trigger
  described in clear original prose, actor and voice distinction, posture and
  gesture pictogram sequence, and immediate action;
- where an ancient Latin dialogue or Ordinary text is unchanged from tracked
  pre-1931 public-domain witnesses (for example *In nomine Patris... Amen*,
  *Dominus vobiscum* / *Et cum spiritu tuo*, *Kyrie* / *Christe*, *Gloria*,
  *Credo*, *Orate, fratres* / *Suscipiat*, Preface dialogue, *Sanctus*,
  *Pater noster*, *Pax Domini*, *Agnus Dei*, *Domine, non sum dignus*,
  *Ite, missa est* / *Deo gratias*), its verified pre-1931 Latin witness,
  pronunciation aid, and concise non-liturgical meaning for Latin or bilingual
  parishes, clearly attributed to the public-domain witness;
- for English-language celebration, clear liturgical-moment cues directing
  servers to their parish's approved *Roman Missal* or pew worship aid for
  exact spoken English text.

## Pictographic, floor-plan, and monochrome graphite visual contract

Every guide integrates three mutually reinforcing monochrome visual layers:

1. **Inline Liturgical Pictogram System (`shared/pictograms.tex`):** uniform
   pure-TikZ vector silhouettes (postures, two-grade bows, single genuflection,
   manual gestures, objects, handoffs, and audible cues) introduced in a visual
   key at the opening and placed beside every action block, role-sheet step,
   and cue card.
2. **Bird's-Eye Sanctuary Floor Plans:** crisp orthographic pure-TikZ plans
   showing freestanding altar, ambo, chair, credence, and tabernacle with ghost
   origin markers, numbered movement trajectories, and high-contrast final
   role capsules—never duplicating a full figure at both ends of one movement.
3. **Monochrome Graphite Elevations and Close-Ups (`shared/artwork/graphite/`):**
   uniform 8-bit grayscale pencil illustrations on seamless `#FFFFFF` ground,
   normalized and verified via `tools/artwork-library`, with zero embedded text,
   numerals, arrows, or borders. TeX owns every role capsule, label, and callout
   overlay. Every raster plate is recorded in `research/artwork-manifest.toml`
   and `research/artwork-manifest.md`.

## Progressive skill tiers, pagination, and flash/cue cards

- **Progressive tiers:** Every role and training unit carries an explicit tier
  badge: **Level 1 (Apprentice)** for posture, gesture, cues, silent waiting,
  book-holding at chair, boat bearer, and torchbearers; **Level 2 (Core
  Server)** for two-server Simple Mass mastery, cross bearer, candle bearers,
  cruets, lavabo, and Communion paten; **Level 3 (Senior Server / MC)** for
  thurifer, solemn deacon handoffs, concelebration coordination, and team
  recovery.
- **Simple Mass pair (`01-simple-mass` and `01-simple-mass-trainer-manual`):**
  exact page-for-page parity (design target 24–32 pages) from one shared
  `shared/simple-mass-ceremony.tex`, with a narrow left trainer rail in the
  trainer manual carrying GIRM loci, universal vs. U.S. vs. local branch keys,
  single-server fallback, and coaching checks.
- **Simple Mass Flash Cards (`01-simple-mass-flash-cards`):** eight-up portrait
  letter sheets (2×4 grid, zero-margin TikZ overlay, fixed 11.5-point text,
  row-mirrored backs for long-edge duplex, odd physical front pages, zero
  standalone cover or terminal sheet). Fronts give the Mass stage, audible or
  visual cue, and prompt; backs give the pictogram strip, immediate action or
  posture rule, and brief GIRM locator.
- **Sung Parish & Solemn-with-Deacon Guides (`02-sung-parish-mass`,
  `03-solemn-mass-with-deacon`):** open with Pictogram Key, Sanctuary Floor
  Plan, and `Choose Your Role` tiered by Level 1–3, followed by standalone
  role sheets, whole-team rehearsal, and appendices (complete chronological
  inventory, rights-clean ritual cue and public-domain Latin reference,
  ministerial boundaries, card-printing key, Scope and Qualifications,
  References, and derived revision stamp). Target 22–34 pages each.
- **Sung & Solemn Cue Cards (`02-sung-parish-mass-cue-cards`,
  `03-solemn-mass-with-deacon-cue-cards`):** six-up portrait letter sheets
  (2×3 grid, mirrored backs, odd physical start pages for Deck 1 [Posture,
  Gesture, and Ritual Cue Cards] and Deck 2 [Role Action and Handoff Cards],
  compact revision and rights notice in the bottom margin of the final back
  sheet, no cover or extra terminal sheet).

## Required records and profile gate

The non-publishable owner keeps:

- `research/scope.md`
- `research/edition-manifest.md`
- `research/response-inventory.md` (ritual cues, PD ancient Latin witnesses, and
  explicit ICEL/2008-Latin non-reproduction boundary)
- `research/pronunciation-audit.md` (Roman pronunciation for the PD ancient
  Latin cues)
- `research/ceremonial-inventory.md` (`SM-*`, `SP-*`, and `SD-*` chronological
  action inventories)
- `research/flash-card-manifest.md` (all Simple, Sung Parish, and Solemn card
  IDs, duplex pairing, and verification state)
- `research/presentation-research.md` (pictographic notation, floor-plan, and
  typography design study)
- `research/artwork-manifest.toml` and `research/artwork-manifest.md`
- `research/source-audit.md`
- `research/production-manifest.md`

Each publishable leaf keeps `research/guide-map.md`, `publication.toml`,
`web-edition.toml`, and `generation-metadata.tex`. The seven publications share
one catalog home in `library/novus-ordo-liturgy.md` under
`## Altar Server Guides`.

Before publication, verify: zero verbatim ICEL 2010 English or withheld
2002/2008 Latin text; complete reconciliation of every cue, action, role sheet,
and card face against canonical inventories; exact page-for-page parity between
`01-simple-mass` and `01-simple-mass-trainer-manual`; odd-page front parity and
row-mirrored duplex alignment on all three card decks; `tools/artwork-library
check` passing on all graphite plates; `tools/document-schema check --phase
content --run-gates`; `tools/native-print-compile` closure; and an independent
blind-reader cold review under `guidance/editorial.md`.
