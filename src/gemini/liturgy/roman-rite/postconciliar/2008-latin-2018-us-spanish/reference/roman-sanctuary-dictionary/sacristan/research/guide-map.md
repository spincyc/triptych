# Mapa de la guía — Diccionario visual para sacristanes

- **Hoja:** `gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary/sacristan`
- **Clase y tipo:** `pictorial-dictionary-postconciliar` (`liturgy-reference-v1`)
- **Función:** Diccionario visual práctico para sacristanes proyectado desde el inventario canónico de la raíz de la familia (`shared/objects/**/*.toml`). Destaca la preparación autorizada en sacristía, disposición de la credencia y el altar, doblado y primer enjuague de lienzos, marcado de libros litúrgicos, cambios de colores estacionales y custodia de vasos y santos óleos sin consejos de conservación no verificados.

## Orden de secciones y láminas

1. `sections/00-clave-y-presbiterio-sacristan.tex` — Introducción de preparación en sacristía, Lámina I, clave de etiquetas normativas, tabla de colores litúrgicos (IGMR 346 en los Estados Unidos), credencia y cirios del altar, Lámina II y preparación del mobiliario principal del presbiterio.
2. `sections/10-vasos-y-comunion.tex` — Lámina III (vasos sagrados y de Comunión) y Lámina X (disposición de la Comunión bajo las dos especies, normas de la USCCB sobre materiales y trasvase previo a la consagración, santos óleos y pila bautismal).
3. `sections/20-lienzos-y-libros.tex` — Lámina IV (doblado y cuidado reverente de los lienzos del altar y de los vasos) y Lámina V (preparación de cintas y pestañas del *Misal Romano*, ciclos del Leccionario, Evangeliario, libro de la sede y atril).
4. `sections/30-servicio-incienso-y-vestiduras.tex` — Lámina VI (vinajeras, cruz procesional, campanilla, hisopo y caldereta), Lámina VII (incensario, carbón y naveta), Lámina VIII (vestiduras de los ministros ordenados) y Lámina IX (hábito coral, capa pluvial y paño de hombros).
5. `sections/90-aparato.tex` — Lista de preparación de la sacristía por momento litúrgico, pronunciación del latín eclesiástico, índices español–latín y latín–español, notas de fuentes por clave, apéndice de alcance y *Referencias*.

## Contrato de derivación

Todas las secciones TeX se generan de manera determinista mediante `shared/generate_editions.py` a partir de los campos `audience_text.sacristan`, `identification`, `edition_disposition` y `ministers_and_handling` del inventario canónico único y se verifican byte por byte con `--check`.
