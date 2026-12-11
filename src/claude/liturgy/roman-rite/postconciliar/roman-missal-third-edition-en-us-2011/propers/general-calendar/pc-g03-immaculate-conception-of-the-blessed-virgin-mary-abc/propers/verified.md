# Immaculate Conception of the Blessed Virgin Mary (`PC-G03-ABC`) — Leaf Composition Audit (Claude edition)

**Leaf:** `pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`
**Registry identity:** parent `PC-G03`, formula key `PC-G03-ABC` (`guidance/liturgy/postconciliar-propers-registry.md`; the edition's `propers/registry/formula-dispositions.md`, *General Calendar solemnity targets*)
**Canonical Missal owner:** [`general-calendar/shared/formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/propers/verified.md`](../../shared/formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/propers/verified.md)
**Collated:** 2026-12-09
**Provider:** Anthropic Claude

This record verifies the composition of the target: which Missal elements the
owner supplies, which Lectionary units this leaf owns, their exact boundaries,
order, chant layers, branches and rights. It cites the owner for every Missal
element and restates none of the owner's edition evidence, locators, checksums
or variation audit. The celebration's dated evidence is in
[`research/context.md`](../research/context.md); the identity and branch
universe in [`instance/manifest.md`](../instance/manifest.md).

## Witnesses for the Lectionary units

| Witness | Identity | Inspection |
| --- | --- | --- |
| *Ordo lectionum Missae*, editio typica altera (1981), no. 689 | `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e` (restricted; identity only) | Read at context resolution on 9 December 2026 in the page image of artifact p. 372 (printed p. 318). Reread at research on 9 December 2026 from a fresh copy that matched SHA-256 `ed4bc14e…` and 21,487,058 bytes, page rendered at 150 dpi: heading, the five units, the tituli, the bracketed incipit of the first reading and the rubric on v. 15b |
| USCCB readings page for 8 December 2026 | State of 9 December 2026, SHA-256 `1d8b51ca…` (see `research/context.md`, *Sources read*) | Heading, Lectionary number 689 and the citations of every unit were read at context resolution; no wording retained |
| USCCB *Liturgical Calendar* 2026 and 2027 | Registered restricted artifacts named in `research/context.md` | The dated entry for 8 December 2026: celebration, rank, colour, citations, Lectionary number |
| Clementine Vulgate, Douay–Rheims (Challoner), *Nova Vulgata* | As named in `research/context.md`, *Boundary checks* | Read at every appointed verse and at the omitted neighbours named below |

The printed United States *Lectionary for Mass* volume was not inspected. The
citations and boundaries below are those of the *Ordo* page image and the
dated USCCB witnesses, which agree except where recorded.

## Ordered textual-unit inventory

| Order | Key | Unit | Locator and boundary | Owner of the text | Status |
| ---: | --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Is 61:10, without the bridegroom clause | canonical owner, finding 1 | required |
| 2 | `collect` | Collect | *Deus, qui per immaculatam Virginis Conceptionem* | canonical owner | required |
| 3 | `first-reading` | First Reading | Gn 3:9-15, 20. *Ordo* titulus *Inimicitias ponam inter semen tuum et semen mulieris*; incipit *[Postquam comedit Adam de ligno,] vocavit eum Dominus Deus*; rubric *Versus 15b interpretari debet secundum hebraicam veritatem*. Omitted: vv. 1-8, 16-19, 21-24 | this leaf | required |
| 4 | `responsorial-psalm` | Responsorial Psalm | Ps 98 (97):1, 2-3ab, 3cd-4; response v. 1a, *Cantate Domino canticum novum, quia mirabilia fecit*. Omitted: vv. 5-9 | this leaf | required |
| 5 | `second-reading` | Second Reading | Eph 1:3-6, 11-12. Titulus *Elegit nos Deus in Christo ante mundi constitutionem*; incipit *Benedictus Deus et Pater Domini nostri*. Omitted: vv. 7-10, 13-14 | this leaf | required |
| 6 | `acclamation` | Alleluia | Cf. Lk 1:28: *Ave, Maria, gratia plena, Dominus tecum, benedicta tu in mulieribus* | this leaf | required |
| 7 | `gospel` | Gospel | Lk 1:26-38. Titulus *Ave, gratia plena, Dominus tecum*; incipit *In illo tempore: Missus est angelus Gabriel* | this leaf | required |
| 8 | `prayer-over-offerings` | Prayer over the Offerings | *Salutarem hostiam* | canonical owner | required |
| 9 | `preface` | Preface | *De mysterio Mariae et Ecclesiae* | canonical owner | required |
| 10 | `communion-antiphon` | Communion Antiphon | *Gloriosa dicta sunt de te, Maria*; no printed locator | canonical owner, finding 2 | required |
| 11 | `prayer-after-communion` | Prayer after Communion | *Sacramenta quae sumpsimus, Domine Deus noster* | canonical owner | required |
| 12 | `solemn-blessing` | Solemn Blessing | *Benedictiones sollemnes* no. 15, *De beata Maria Virgine* | canonical owner | optional |

Gloria and Creed are said by the formulary's rubrics; they are Order of Mass
texts and carry no key.

## Chant layers

The Missal's Entrance and Communion antiphons are the studied layer; the ICEL
Antiphonary's *Graduale Romanum* sub-line is a compiler's assignment and is not
an appointment (owner). Responsorial Psalm and Alleluia verse are the
Lectionary's. Sung substitutes under GIRM 48, 61, 62 a and 87 are permitted and
unselected (`entrance-or-communion-chant-substitution`,
`psalm-or-acclamation-chant-substitution`); no Offertory chant is appointed
(`offertory-chant`).

## Branches

The branch IDs, authorities and statuses are those of
[`instance/manifest.md`](../instance/manifest.md), *Branch universe*, with
their authorities in `research/context.md`, *Branches*. No branch adds or
replaces an appointed reading. The Preface is the formulary's own in every
Eucharistic Prayer branch.

## Discrepancies

1. **Psalm division.** The *Ordo* page image prints `Ps 97, 1. 2-3ab. 3bc-4`,
   whose third strophe overlaps its second. The USCCB page prints Psalm 98:1,
   2-3ab, 3cd-4. Vulgate Ps 97:3 has four cola (mercy and truth remembered to
   the house of Israel; the ends of the earth have seen the salvation of our
   God), so `3cd` is the only division that does not repeat `3b`. This record
   follows the United States witness and records the *Ordo*'s reading as a
   probable misprint; no erratum was found or searched for beyond the
   variation list named by the owner. The provider-neutral finding aid
   `src/sources/calendars/postconciliar/propers.yaml` copied `3bc-4` when this
   record was first written. Since 10 December 2026 (commit `e7af293e96`, by
   that file's owner) it carries `3cd-4`, as the United States page and this
   record do, and records the *Ordo* page's `3bc-4` in the celebration's
   notes. It was read at that state at the
   revision of this leaf (run `b9ee489b4bb28f17`). It is a lead; this record
   controls, and it was not edited here.
2. **Response locus.** *Ordo* `1a`; USCCB page `(1)`. The response is the
   first half of v. 1 in both.
3. **Psalm numbering.** The *Ordo* numbers the psalm 97 (Vulgate); the United
   States witnesses 98 (Hebrew). Verse numbers agree.
4. **Study-text divergences** at Gn 3:15 (*ipsa*), Eph 1:6 (*in dilecto Filio
   suo*), Lk 1:28 (*benedicta tu in mulieribus* in the Gospel) and Lk 1:35
   (*ex te*), recorded with their required notices in `research/context.md`,
   *Boundary checks*, and developed in `research/scope.md`.

## Rights dispositions

- Lectionary English (CCD/USCCB) and the approved Missal English (ICEL):
  not reproduced. Citations and short identifying phrases only.
- The *Ordo* and the 2002 *Missale Romanum*: treated as restricted; short Latin
  incipits, tituli and rubrics quoted for identification only.
- Scripture study text: Douay–Rheims (Challoner), public domain, labelled as a
  study translation, not the proclaimed text; Clementine Vulgate for Latin
  comparison.
- Orations, Preface and blessing: Latin incipit and original description,
  under the owner's rights disposition.
