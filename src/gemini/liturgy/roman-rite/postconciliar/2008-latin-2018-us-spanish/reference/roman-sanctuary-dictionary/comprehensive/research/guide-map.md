# Mapa de guía — Edición de referencia completa (es-US)

- **Hoja:** `gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary/comprehensive`
- **Clase:** `pictorial-dictionary-postconciliar` (`liturgy-reference-v1`)
- **Función:** Edición principal de referencia completa proyectada desde el inventario canónico en la raíz propietaria de la familia (`shared/objects/**/*.toml` y `shared/schema/plates-and-editions.toml`), reutilizando las diez láminas de grafito monocromo compartidas sin duplicación binaria.

## Orden de secciones y láminas

1. `sections/00-clave-y-presbiterio.tex` — Orientación inicial, Lámina I (composición completa del presbiterio), clave de etiquetas normativas, cuadro de colores litúrgicos (IGMR 346 en los Estados Unidos) y entradas de `Credencia` y `Cirios del altar`.
2. `sections/10-mobiliario-del-presbiterio.tex` — Lámina II y mobiliario principal (`Altar`, `Ambón`, `Sede presidencial`, `Sagrario`, `Lámpara del Santísimo`).
3. `sections/20-vasos-sagrados.tex` — Lámina III y vasos sagrados y de Comunión (`Cáliz`, `Patena`, `Copón`, `Portaviático`, `Cáliz de Comunión`, `Jarra de vino`).
4. `sections/30-lienzos-del-altar.tex` — Lámina IV y cinco lienzos del altar y de los vasos (`Mantel del altar`, `Corporal`, `Purificador`, `Palia`, `Manutergio`).
5. `sections/40-libros-liturgicos.tex` — Lámina V y cinco libros litúrgicos y atriles (`Misal Romano`, `Leccionario`, `Evangeliario`, `Libro de la sede` —aclarando que *Excerpts from the Roman Missal*, confirmado el 1 de marzo de 2017, Prot. n. 103/16, y publicado en 2018, es la edición complementaria en inglés de la USCCB sin volumen oficial paralelo en español, por lo que las parroquias hispanohablantes emplean el *Misal Romano* completo de 2018 o ediciones de sede debidamente aprobadas conforme a IGMR 118a—, `Atril del Misal`).
6. `sections/50-servicio-e-incienso.tex` — Lámina VI (utensilios procesionales y de servicio: `Vinajeras`, `Cruz procesional`, `Campanilla del presbiterio`, `Hisopo y caldereta`) y Lámina VII (`Incensario`, `Naveta`).
7. `sections/60-vestiduras-y-ministerios.tex` — Cuadro de distinción de ministerios, Lámina VIII (vestiduras ordenadas en la Misa) y Lámina IX (hábito coral y vestiduras ceremoniales solemnes).
8. `sections/70-comunion-y-ritos-conexos.tex` — Lámina X (disposición para la Comunión bajo las dos especies, `Santos óleos y crismeras`, `Pila bautismal`).
9. `sections/80-formas-posconciliares-superadas.tex` — Sección cronológica separada con tres formas posconciliares históricamente superadas (1967–2011).
10. `sections/90-pronunciacion-e-indices.tex` — Apéndice A (Pronunciación de términos latinos para hispanohablantes) y Apéndice B (Índices español–latín y latín–español).
11. `sections/95-cronologia-y-notas.tex` — Apéndice C (Tabla cronológica de cambios posconciliares, 1963–2021) y Apéndice D (Notas de fuentes por clave).
12. `sections/98-alcance-y-referencias.tex` — Apéndice E (Alcance, edición y precisiones) y Referencias.

## Contrato de derivación

Todas las secciones TeX de `comprehensive/sections/` son generadas de forma determinista por `shared/generate_editions.py` y verificadas byte a byte con `--check`. No se mantienen ediciones independientes de prosa dentro de `comprehensive/sections/`.
