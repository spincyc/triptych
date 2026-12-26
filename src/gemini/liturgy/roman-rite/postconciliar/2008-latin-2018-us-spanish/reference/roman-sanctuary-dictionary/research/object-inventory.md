# Inventario canónico de objetos

> Derivado mecánicamente de `shared/objects/**/*.toml` mediante `shared/generate_editions.py`.
> No editar a mano esta tabla; actualizar los registros TOML canónicos y volver a ejecutar `--write`.

- **Edición-región declarada:** `2008-latin-2018-us-spanish` (*Missale Romanum* 2002/2008 + *Misal Romano, tercera edición* para los EE. UU., 2018)
- **Fecha de vigencia:** 2026-12-26
- **Total de registros canónicos:** 43 (40 objetos vigentes del presbiterio posconciliar + 3 formas posconciliares históricamente superadas)

## Objetos vigentes del presbiterio posconciliar

| ID | Español | Latín | Categoría | Condición | Límite del monaguillo | Equivalente 1962 | Lámina | Nota |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `pc-obj-altar` | Altar | *Altare* | `sanctuary-furnishings` | `required` | `recognizes-only` | `materially changed` | Lámina II | N01 |
| `pc-obj-ambo` | Ambón | *Ambo* | `sanctuary-furnishings` | `required` | `recognizes-only` | `newly provided` | Lámina II | N02 |
| `pc-obj-presidential-chair` | Sede presidencial | *Sedes sacerdotis celebrantis* | `sanctuary-furnishings` | `required` | `clergy-reserved` | `materially changed` | Lámina II | N03 |
| `pc-obj-credence-table` | Credencia | *Abacus* | `sanctuary-furnishings` | `required` | `prepares` | `continued` | Lámina I | N04 |
| `pc-obj-tabernacle` | Sagrario | *Tabernaculum* | `sanctuary-furnishings` | `required` | `clergy-reserved` | `materially changed` | Lámina II | N05 |
| `pc-obj-sanctuary-lamp` | Lámpara del Santísimo | *Lampas peculiaris* | `sanctuary-furnishings` | `required` | `recognizes-only` | `continued` | Lámina II | N06 |
| `pc-obj-chalice` | Cáliz | *Calix* | `sacred-vessels` | `required` | `prepares` | `materially changed` | Lámina III | N08 |
| `pc-obj-paten` | Patena | *Patena* | `sacred-vessels` | `required` | `prepares` | `materially changed` | Lámina III | N09 |
| `pc-obj-ciborium` | Copón | *Pyxis* | `sacred-vessels` | `provided` | `prepares` | `continued` | Lámina III | N10 |
| `pc-obj-pyx` | Portaviático | *Pyxis parva* | `sacred-vessels` | `provided` | `recognizes-only` | `continued` | Lámina III | N11 |
| `pc-obj-communion-cup` | Cáliz de Comunión | *Calix* | `sacred-vessels` | `territorial adaptation` | `prepares` | `newly provided` | Lámina III | N12 |
| `pc-obj-flagon` | Jarra de vino | *Lagoena* | `sacred-vessels` | `permitted` | `handles` | `no established counterpart` | Lámina III | N14 |
| `pc-obj-altar-cloth` | Mantel del altar | *Mappa* | `linens` | `required` | `prepares` | `materially changed` | Lámina IV | N15 |
| `pc-obj-corporal` | Corporal | *Corporale* | `linens` | `required` | `prepares` | `continued` | Lámina IV | N16 |
| `pc-obj-purificator` | Purificador | *Purificatorium* | `linens` | `required` | `prepares` | `continued` | Lámina IV | N17 |
| `pc-obj-pall` | Palia | *Palla* | `linens` | `optional` | `prepares` | `optional` | Lámina IV | N18 |
| `pc-obj-lavabo-towel` | Manutergio | *Manutergium* | `linens` | `required` | `presents` | `continued` | Lámina IV | N19 |
| `pc-obj-roman-missal` | Misal Romano | *Missale Romanum* | `liturgical-books` | `required` | `presents` | `materially changed` | Lámina V | N20 |
| `pc-obj-lectionary` | Leccionario | *Lectionarium* | `liturgical-books` | `required` | `prepares` | `materially changed` | Lámina V | N21 |
| `pc-obj-book-of-the-gospels` | Evangeliario | *Evangeliarium* | `liturgical-books` | `provided` | `recognizes-only` | `changed use` | Lámina V | N22 |
| `pc-obj-book-of-the-chair` | Libro de la sede | — (sin edición típica latina) | `liturgical-books` | `optional` | `presents` | `no established counterpart` | Lámina V | N23 |
| `pc-obj-missal-stand` | Atril del Misal | *Pulpitum* | `liturgical-books` | `customary` | `handles` | `continued` | Lámina V | N24 |
| `pc-obj-cruets` | Vinajeras | *Urceoli* | `service-and-incense` | `required` | `presents` | `continued` | Lámina VI | N13 |
| `pc-obj-processional-cross` | Cruz procesional | *Crux processionalis* | `service-and-incense` | `required` | `carries` | `changed use` | Lámina VI | N25 |
| `pc-obj-altar-candles` | Cirios del altar | *Candelabra cum cereis* | `service-and-incense` | `required` | `handles` | `materially changed` | Lámina I | N26 |
| `pc-obj-sanctuary-bells` | Campanilla del presbiterio | *Campanula* | `service-and-incense` | `optional` | `handles` | `optional` | Lámina VI | N27 |
| `pc-obj-aspergillum-aspersorium` | Hisopo y caldereta | *Aspergillum et aspersorium* | `service-and-incense` | `optional` | `presents` | `changed use` | Lámina VI | N28 |
| `pc-obj-thurible` | Incensario | *Turibulum* | `service-and-incense` | `optional` | `handles` | `changed use` | Lámina VII | N29 |
| `pc-obj-incense-boat` | Naveta | *Navicula* | `service-and-incense` | `optional` | `presents` | `continued` | Lámina VII | N30 |
| `pc-obj-alb` | Alba | *Alba* | `vesture-and-ministry` | `required` | `handles` | `changed use` | Lámina VIII | N31 |
| `pc-obj-cincture` | Cíngulo | *Cingulum* | `vesture-and-ministry` | `provided` | `handles` | `optional` | Lámina VIII | N32 |
| `pc-obj-amice` | Amito | *Amictus* | `vesture-and-ministry` | `provided` | `handles` | `optional` | Lámina VIII | N33 |
| `pc-obj-stole` | Estola | *Stola* | `vesture-and-ministry` | `required` | `clergy-reserved` | `changed use` | Lámina VIII | N34 |
| `pc-obj-chasuble` | Casulla | *Casula* | `vesture-and-ministry` | `required` | `clergy-reserved` | `continued` | Lámina VIII | N35 |
| `pc-obj-dalmatic` | Dalmática | *Dalmatica* | `vesture-and-ministry` | `provided` | `clergy-reserved` | `continued` | Lámina VIII | N36 |
| `pc-obj-cassock-surplice` | Sotana y sobrepelliz | *Vestis talaris et superpelliceum* | `vesture-and-ministry` | `permitted` | `handles` | `changed use` | Lámina IX | N37 |
| `pc-obj-cope` | Capa pluvial | *Pluviale* | `vesture-and-ministry` | `provided` | `clergy-reserved` | `continued` | Lámina IX | N38 |
| `pc-obj-humeral-veil` | Paño de hombros | *Velum humerale* | `vesture-and-ministry` | `provided` | `presents` | `changed use` | Lámina IX | N39 |
| `pc-obj-holy-oils-stocks` | Santos óleos y crismeras | *Olea sancta et vasa oleorum* | `sacramental-adjacent` | `required` | `moves-only-by-direction` | `materially changed` | Lámina X | N40 |
| `pc-obj-baptismal-font` | Pila bautismal | *Fons baptismalis* | `sacramental-adjacent` | `required` | `recognizes-only` | `materially changed` | Lámina X | N07 |

## Formas posconciliares históricamente superadas (separación cronológica)

| ID | Forma | Latín | Período | Acto normativo | Condición | Nota |
| --- | --- | --- | --- | --- | --- | --- |
| `pc-obj-hist-subdeacon-tunicle-maniple` | Tunicela del subdiácono y manípulo | *Tunicella et manipulus* | 1967–1972 | Tres abhinc annos (1967), n. 25; Ministeria quaedam (1972); Missale Romanum (1975); Ceremonial de los Obispos (1984), n. 56 | `superseded` | N41 |
| `pc-obj-hist-fragile-vessels-pouring` | Vasos frágiles, trasvase con jarra y purificación laica | *Vasa fragilia et infusio* | 1970–2006/2011 | IGMR (2002/2008), nn. 279 y 328–330; Redemptionis Sacramentum (2004), nn. 106, 117 y 119; carta de la Congregación para el Culto Divino (octubre de 2006); Normas de la USCCB (2011), n. 53 | `superseded` | N42 |
| `pc-obj-hist-1970-sanctuary-clarifications` | Precisiones sobre presbiterio, cruz, sagrario, sacras y velo (1970–1975) | *Crux, tabernaculum, tabellae et velum* | 1970–2002/2008 | Respuesta de la Congregación para el Culto Divino (25 de septiembre de 2000, Prot. N. 2036/00/L); IGMR (2002/2008), nn. 118c, 299, 306, 308 y 314–315 | `superseded` | N43 |
