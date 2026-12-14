# Lectura independiente y registro de revisión integral (Navidad, 1962, es-US)

## Revisión inicial del 13 de diciembre de 2026

| Pasaje | Observación y respuesta |
| --- | --- |
| 05, 5 | Faltaba el enlace directo a la semana del 25 al 31. Añadido junto a las lecturas iniciales. |
| 15, 25; 35, 33; 95, 24 | La expresión «entre semana» podía excluir el sábado. Se precisa «de lunes a sábado» o «las fechas que no caen en domingo». |
| 30, 39 | El enlace ahora lleva directamente a la explicación bautismal del texto. |
| 95, 7 | Las primeras Vísperas pertenecen a la fiesta que inauguran: 24 dic. por la tarde (Navidad) y 5 ene. por la tarde (Epifanía, RG 72). |

## Actualización integral dirigida (14 de diciembre de 2026)

Se atendieron de manera completa todos los hallazgos bloqueantes y serios de la revisión fría (`C62-01` a `C62-05`) conservando el título (*Navidad. Lo que oyeron los pastores*), la estructura de trece secciones y la voz pastoral cálida del proveedor GPT:

1. **Desarrollo completo del manual estacional (de 15 pp. / ~8,271 palabras a 40 pp. / ~27,250 palabras):**
   - Ampliación teológica, histórica, pastoral y litúrgica de los doce días estrictos del *Tempus Nativitatis* (primeras Vísperas del 24 de diciembre hasta Nona del 5 de enero inclusive bajo el *Codex Rubricarum* de 1960).
   - Teología de la Encarnación, unión hipostática, *Theotokos* (Éfeso 431) y *admirabile commercium*; historia romana (354 *Depositio Martyrum*, Oriente–Occidente, Santa María la Mayor, *Kalenda*, *Veronense*, *Hadrianum*, santa Anastasia, san Telesforo, 1570, 1913, 1955 y 1960); vida doméstica, confesión, Eucaristía, la escalera de Lisieux (1886) y precepto vigente (CIC 1983 cc. 1246–1248, norma USCCB de 1991/1992 y decreto particular del obispo de Honolulu del 23 de marzo de 1992).
2. **Tesoro completo de oraciones recibidas (`92-prayers.tex`):**
   - Sustitución de la sección mínima de 6 piezas por 11 colectas y prefacio latinos de dominio público (Vigilia, tres Misas de Navidad, Prefacio de la Natividad, Esteban, Juan, Inocentes, Domingo en octava, 1 de enero y Santísimo Nombre), 12 textos hímnicos/antifonales latinos con saltos de estrofa limpios para impresión y web (*Kalenda*, *Jesu, Redemptor omnium*, *A solis ortus cardine*, *Adeste, fideles*, *O magnum mysterium*, *Hodie Christus natus est*, *Salvete, flores Martyrum*, *O admirabile commercium*, *Quando natus es*, *Jesu dulcis memoria*, *Alma Redemptoris Mater* navideño y *Te Deum laudamus*), cada uno con guía doctrinal en español sin inventar traducciones vocales litúrgicas, más 9 salmos y cánticos bíblicos verbatim de Félix Torres Amat (1883–1884) claramente rotulados como textos de estudio dentro de `spanishwitness`.
3. **Eliminación total de intermediarios ingleses y trazabilidad primaria:**
   - Eliminadas todas las referencias inglesas (NABRE, Bute 1908, NPNF, Mount Melleray, Washbourne, dominicos ingleses, Mackey, Taylor, Shepherd y URLs vaticanas en inglés).
   - Creado `research/renderings.toml` con 39 registros verificados (28 traducciones propias directas del griego o latín, 2 originales españoles de fray Luis de León y 9 textos de estudio de Torres Amat).
   - Reconstruido `research/source-bindings.toml` con 72 registros primarios (69 inspeccionados con huella canónica `source_fingerprint`).
   - Declaradas explícitamente en `99-references.tex` la atribución **CC BY-SA 4.0** de Sophia Scriptura para los *Tratados sobre san Juan* de san Agustín y las dedicaciones **CC0 1.0** de Emendatio y Sophia Scriptura.
4. **Revisión ciega final sobre los cuatro ejes editoriales:**
   - **Precisión litúrgica y canónica:** Al inspeccionar directamente el pasaje `RG 69` de *AAS 52 (1960)*, p. 607, se detectó y corrigió una contradicción en `95-about.tex`: cuando el 26, 27 o 28 de diciembre cae en domingo, prevalece el domingo dentro de la octava (con conmemoración ordinaria del santo de II clase, salvo fiesta particular de I clase), en plena coherencia con el capítulo 7 (`40-simeon-and-anna.tex`). La tabla de 7 filas fue verificada computacionalmente para todas las Navidades de 2000 a 2399.
   - **Registro y trato al lector:** Unificación completa en `ustedes` en todo el manual (`05`–`95`), cero *vosotros* en prosa propia, cero etiquetas de estilo en los encabezados de `spanishwitness` (0 advertencias `scit`), sustitución de vocabulario vago (`horizonte` en `50-until-the-star.tex`), renombrado de etiqueta `\label{christmas-colectas}` para eliminar fugas léxicas inglesas y depuración de falsos positivos en `35-witnesses-to-the-child.tex` y `99-references.tex`.
   - **Metadatos y publicación:** Armonizada `series-line = "Manual de los tiempos litúrgicos de Triptych"` en `publication.toml`, limpiado `web-edition.toml` (sin el vestigio de Adviento y sin sellos prematuros `inspected*`) y conservada la contribución de `GPT-6` en `generation-metadata.tex` junto con la contribución veraz de `gemini-4-neon`.
   - **Maquetación impresa y edición web:** PDF a dos pasadas de 40 páginas (0 errores, 0 *overfull hboxes*, 0 advertencias tipográficas, índice en una sola página con `Referencias`, página final equilibrada sin huérfana de solo colofón); Markdown web con 0 comandos TeX crudos, 111 enlaces internos verificados y estrofas limpias.

## Cierre de hallazgos de la verificación fría independiente V2 (14 de diciembre de 2026)

Se corrigieron los 10 hallazgos (`CHR-R1`–`CHR-R10`) señalados por el verificador frío independiente V2:

| ID | Corrección aplicada |
| --- | --- |
| `CHR-R1` | Corregida `sections/95-about.tex:32` para concordar con `RGMR 509–510 b` y el cap. 5 (`30-night-dawn-and-day.tex:81`): en la tercera Misa de Navidad el último Evangelio se omite (eliminando la referencia pre-1960 a Mt 2, 1–12). Normalizada la mención en `30-night-dawn-and-day.tex:81`. |
| `CHR-R2` | Añadida santa Teresa del Niño Jesús (*Histoire d'une âme*, cap. V, edición francesa de 1912) a `99-references.tex` y `source-bindings.toml`; retirados Pedro Crisólogo `148` y números de rúbricas no citados en `99-references.tex`; completados en `99-references.tex` y `source-bindings.toml` Tomás de Aquino (`III q.35 a.1` y `III q.83 a.2 ad 2`, edición Leonina latina), Ambrosio (`II, 43` inspeccionado en CSEL 32/4 y lectura VIII p. 188), Crisóstomo (`Tito 5, 1 y 3`) y apéndice de san Telesforo del Breviario de 1888 (`pp. 22*--23*`). |
| `CHR-R3` | Eliminada la URL inglesa de la USCCB en `99-references.tex` (cita en texto llano del decreto de 1991/1992): 0 URLs inglesas en toda la obra. |
| `CHR-R4` | Sustituido `arco` metafórico en `10-a-child-in-swaddling-clothes.tex:43` y `15-christmas-at-rome.tex:11`; retirada la aclaración defensiva en `40-simeon-and-anna.tex:7` y la negación apologética «no es una fórmula mágica» en `50-until-the-star.tex:29`. |
| `CHR-R5` | Sustituido «Venid, adoremos al Señor» en `92-prayers.tex:245` por glosa en tercera persona sin *vosotros*. |
| `CHR-R6` | Corregido `cuatro reformas concretas` a `tres reformas concretas` en `15-christmas-at-rome.tex:39`. |
| `CHR-R7` | Añadido `(salvo cuando coincide con domingo)` a la regla de Honolulu en `20-keeping-the-feast.tex:41` en concordancia con `95-about.tex:47`. |
| `CHR-R8` | Añadido `\hline` tras la fila de encabezado en `95-about.tex:15` para generar un encabezado Markdown limpio en la edición web. |
| `CHR-R9` | Añadidas etiquetas de subsección (`christmas-matins`, `christmas-midnight-mass`, `christmas-dawn-mass`) en `30-night-dawn-and-day.tex` y alineados los enlaces y títulos de sección en `90-the-daily-course.tex`. |
| `CHR-R10` | Mantenida la grafía uniforme `Honolulu` y suavizadas las autorreferencias (`este libro`, `este manual`, `en estas páginas`) en `05`, `20`, `90` y `95`. |
