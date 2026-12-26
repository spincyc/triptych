# Mapa de la guía — Diccionario visual para el público general

- **Hoja:** `gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary/general-reader`
- **Clase y tipo:** `pictorial-dictionary-postconciliar` (`liturgy-reference-v1`)
- **Función:** Panorama visual conciso para el lector católico general, proyectado desde el inventario canónico de la raíz de la familia (`shared/objects/**/*.toml`). Destaca la identificación visual, el uso litúrgico en la Misa, el simbolismo documentado en la liturgia y los Padres, y la continuidad o evolución respecto del *Misal Romano* de 1962.

## Orden de secciones y láminas

1. `sections/00-presbiterio-y-mobiliario.tex` — Introducción para el público general, Lámina I, clave de etiquetas de vigencia, tabla de colores litúrgicos (IGMR 346), Lámina II y entradas concisas del mobiliario del presbiterio.
2. `sections/10-vasos-y-lienzos.tex` — Lámina III (vasos sagrados y de Comunión) y Lámina IV (lienzos del altar y de los vasos).
3. `sections/20-libros-servicio-e-incienso.tex` — Lámina V (libros litúrgicos y atriles), Lámina VI (utensilios procesionales y de servicio) y Lámina VII (incienso).
4. `sections/30-vestiduras-y-comunion.tex` — Lámina VIII (vestiduras de los ministros ordenados), Lámina IX (hábito coral y vestiduras ceremoniales solemnes) y Lámina X (Comunión bajo las dos especies, santos óleos y pila bautismal).
5. `sections/40-continuidad-posconciliar.tex` — Síntesis tabular de continuidad y evolución frente al *Misal Romano* de 1962 y sección cronológica separada de formas posconciliares históricamente superadas (1967–2011).
6. `sections/90-aparato.tex` — Pronunciación del latín eclesiástico, índices español–latín y latín–español, notas de fuentes por clave, apéndice de alcance y *Referencias*.

## Contrato de derivación

Todas las secciones TeX se generan de manera determinista mediante `shared/generate_editions.py` a partir de los campos `audience_text.general_reader`, `symbolism` y `counterpart_1962` del inventario canónico único y se verifican byte por byte con `--check`.
