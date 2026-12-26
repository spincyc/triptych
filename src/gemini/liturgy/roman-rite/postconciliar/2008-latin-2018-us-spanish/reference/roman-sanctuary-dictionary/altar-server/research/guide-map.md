# Mapa de la guía — Diccionario visual para monaguillos

- **Hoja:** `gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary/altar-server`
- **Clase y tipo:** `pictorial-dictionary-postconciliar` (`liturgy-reference-v1`)
- **Función:** Diccionario visual práctico para monaguillos proyectado desde el inventario canónico de la raíz de la familia (`shared/objects/**/*.toml`). Cubre los cuarenta objetos vigentes del presbiterio que el monaguillo encuentra en la Misa —incluidos los reservados al clero, que aprende a reconocer con reverencia sin tocarlos—, destacando ubicación, entregas, límites ministeriales, confusiones frecuentes y seguridad inmediata.

## Orden de secciones y láminas

1. `sections/00-clave-y-presbiterio-monaguillo.tex` — Orientación del servicio, Lámina I (perspectiva completa del presbiterio), clave de etiquetas normativas y entradas de credencia y cirios del altar.
2. `sections/10-mobiliario-del-presbiterio.tex` — Lámina II y límites de servicio en torno al altar, el ambón, la sede presidencial, el sagrario y la lámpara del Santísimo.
3. `sections/20-vasos-y-lienzos.tex` — Lámina III (vasos sagrados y de Comunión) y Lámina IV (lienzos del altar y de los vasos) con límites claros entre preparación previa y manejo reservado al clero o acólito instituido.
4. `sections/30-libros-servicio-e-incienso.tex` — Lámina V (libros litúrgicos y atriles), Lámina VI (utensilios procesionales y de servicio) y Lámina VII (incensario, carbón y naveta), con atención especial a porte, entregas, toque de campanilla y seguridad con fuego y carbón.
5. `sections/40-vestiduras-y-ministros.tex` — Cuadro de distinción de ministerios, Lámina VIII, Lámina IX y Lámina X para distinguir con exactitud al obispo, presbítero, diácono, acólito instituido, lector instituido, ministro extraordinario y monaguillo.
6. `sections/90-aparato.tex` — Cuadro de consulta rápida para monaguillos, pronunciación del latín eclesiástico, índices español–latín y latín–español, notas de fuentes por clave, apéndice de alcance y *Referencias*.

## Contrato de derivación

Todas las secciones TeX se generan de manera determinista mediante `shared/generate_editions.py` a partir de los campos `audience_text.altar_server` y `ministers_and_handling` del inventario canónico único y se verifican byte por byte con `--check`.
