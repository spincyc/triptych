# Artwork revision: 1 December 2026

Revision date: 2026-12-01 (America/Chicago).

This revision expands the Low Mass pencil sequence from fourteen to twenty
active scenes and corrects five existing plates across Low Mass and Solemn Mass.
All eleven new or replaced assets are project-created AI-generated monochrome
graphite illustrations on pure white backgrounds matching the `2026` master
altar, vestments, and line weight (`ASG-ART-001-lm-start-2026.png`), normalized
to 8-bit grayscale via `tools/artwork-library normalize`. The built-in
`image-generator` subagent did not expose its underlying model/version string.
TeX continues to own all role capsules, step references, and captions; zero
text, arrows, numerals, borders, or watermarks are baked into the rasters.

## Scope of changes

- **Six new Low Mass scenes (`ASG-ART-032` through `ASG-ART-037`)**:
  - `ASG-ART-032`: Entrance from the sacristy walking right to left across the
    sanctuary floor — Second Acolyte leading, First Acolyte behind, Priest last
    carrying the veiled chalice with flat square burse and left-forearm maniple,
    with no chalice yet on the altar center.
  - `ASG-ART-033`: *Adiutorium nostrum in nomine Domini* — right-rear
    three-quarter view showing the upright priest and both upright kneeling
    acolytes simultaneously raising their anatomical right hands to their
    foreheads for the Sign of the Cross.
  - `ASG-ART-034`: Priest's *Confiteor* — left-rear three-quarter view showing
    the priest bowed deeply at the waist (left-forearm maniple hanging straight
    down) while both acolytes kneel completely upright with hands joined.
  - `ASG-ART-035`: Servers' *Confiteor* — matching left-rear three-quarter view
    showing the priest standing completely upright (left-forearm maniple
    visible) while both kneeling acolytes bow deeply (~45–50°) and draw their
    arms inward to strike their breasts (*mea culpa*).
  - `ASG-ART-036`: Foot-prayer versicles (*Deus, tu conversus* through *Dominus
    vobiscum*) — matching left-rear three-quarter view showing the priest and
    both kneeling acolytes moderately bowed (head and shoulders) together with
    joined hands.
  - `ASG-ART-037`: Final Blessing — frontal view showing the priest centered on
    the predella facing the people, right hand raised in blessing, left hand
    below his breast with left-forearm maniple visible, while both acolytes
    kneel on Step 1 slightly bowed and making the Sign of the Cross.
- **Five rubrically corrected replacement plates**:
  - `ASG-ART-027` (Gospel opening): Replaced two-servers-on-left scene so ONLY
    First Acolyte stands with the priest on the Gospel (left) side facing right
    toward him (to the priest's left), while Second Acolyte stands separately on
    Step 1 at the Epistle (right) side facing left toward the Gospel.
  - `ASG-ART-020` (Last Gospel): Removed erroneous hanging maniple from the
    priest's anatomical right forearm via surgical 1:1 local inpaint composited
    seamlessly onto the crisp `1944×809` plate.
  - `ASG-ART-021` (Recession): Removed erroneous right-forearm maniple from the
    viewer-facing right side of the priest; TeX tags updated to match entrance
    order (*eodem ordine quo venerat*: Second leads, First follows, Priest last).
  - `ASG-ART-028` (Offertory formation): Moved the single uncovered chalice
    inboard onto the corporal between the right altar card and the Epistle
    candlestick (plain empty mensa outboard of the candle), and placed the short
    maniple on the priest's anatomical left (picture-right) forearm while
    keeping both boys holding their wine and water cruets and the priest's hands
    empty waiting to receive.
  - `ASG-ART-030` (Solemn Mass ablutions): Replaced the adult subdeacon's
    incorrect dark cassock collar and gathered surplice across all three panels
    with a white folded amice, smooth straight-cut Roman tunicle with parallel
    vertical clavi, alb, and left-forearm maniple while retaining the young
    acolyte's black cassock and surplice.

## Normalized asset inventory

| Logical ID | File | Dimensions | Bytes | Normalized SHA-256 | Consumers |
| --- | --- | --- | ---: | --- | --- |
| `ASG-ART-020` | `shared/artwork/pencil/ASG-ART-020-lm-last-gospel-2026.png` | `1944×809` | 574,736 | `5122ed615210e062e0c42a1c438c0d4b2d63f55ec54abaefd3eb26339ada0e85` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-021` | `shared/artwork/pencil/ASG-ART-021-lm-recession-2026.png` | `1414×592` | 343,986 | `245f5a0f5ec4fde19f8b1d14d0ff534d0bc055d66b04969f2b806d838dcafc80` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-027` | `shared/artwork/pencil/ASG-ART-027-lm-gospel-opening-2026.png` | `1356×667` | 387,337 | `4b277e01dba6cd0ff62d656f8842bb2824b1efe87cf3e29f438721e6ac17791f` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-028` | `shared/artwork/pencil/ASG-ART-028-lm-offertory-formation-2026.png` | `1400×591` | 317,765 | `8cbf8b0535685f472b6001393754539040cc65343443b0b1ed6826df16580640` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-030` | `shared/artwork/pencil/ASG-ART-030-so-subdeacon-ablutions-2026.png` | `1416×732` | 447,711 | `087e3ab61f6b809a8f8de9fbfc6f8e1f3c3fa0c1be1a3de648b2d56055f5c33a` | `03-solemn-mass` |
| `ASG-ART-032` | `shared/artwork/pencil/ASG-ART-032-lm-entrance-2026.png` | `1413×593` | 342,148 | `a9e25a914b0a8ff318590feee24d1202e0ed1bb4137daab4d2d5d7919dc0ffd9` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-033` | `shared/artwork/pencil/ASG-ART-033-lm-adiutorium-2026.png` | `1371×721` | 399,533 | `20a837ca9b3cb355ef9dfdbfeec72db40ff52754679410d3faa0a49c1eb12ce0` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-034` | `shared/artwork/pencil/ASG-ART-034-lm-priest-confiteor-2026.png` | `1339×729` | 376,272 | `dc18cc8cb38fb98329803d66096e1b763de18ef7a3231a99c2dbb8f6247340e4` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-035` | `shared/artwork/pencil/ASG-ART-035-lm-server-confiteor-2026.png` | `1344×729` | 399,107 | `19a103e32add57fc8391909c0608c1c4714fda47786ab4e11d64bc71a3586833` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-036` | `shared/artwork/pencil/ASG-ART-036-lm-foot-versicles-2026.png` | `1340×705` | 390,234 | `dd399289047aba962f1384afca81e6777cacf85edc81dd43c796e39f20537021` | `01-low-mass`, `01-low-mass-trainer-manual` |
| `ASG-ART-037` | `shared/artwork/pencil/ASG-ART-037-lm-blessing-2026.png` | `1368×736` | 369,681 | `7ed66cd76cd5edd1305f981e1d749935bf0bbc99383817aa5a5e49afd166b731` | `01-low-mass`, `01-low-mass-trainer-manual` |

## Review bounds

All eleven assets were inspected individually as pre-normalization rasters and
again in full-resolution PDF renders of `01-low-mass` (30 pages),
`01-low-mass-trainer-manual` (30 pages), and `03-solemn-mass` (31 pages),
confirming monochrome consistency, anatomical vestment accuracy (left-forearm
maniple, subdeacon amice/tunicle, plain surplices), walking/facing direction,
exact actor count, absence of baked text/arrows, and TeX role-capsule alignment.
This is AI-agent screen verification only; no physical-printer, child-reader,
or external ecclesiastical review was performed.
