# Lectura independiente y revisión integral del Tiempo de Navidad

## Primera lectura independiente (13 de diciembre de 2026)

Una segunda instancia de GPT ajena a la redacción original leyó el manuscrito
inicial en español y verificó dos recorridos completos del calendario
(Navidad en viernes 2026-2027 y Navidad en domingo 2022-2023), incorporando la
concordancia del Sal 147 en Torres Amat (1-2, 3-4 y 8-9), la prioridad de la
Sagrada Familia sobre los días de la octava y el enlace de las ferias
posteriores a la Epifanía con las memorias de los santos de enero.

## Revisión crítica en frío y actualización erudita (14 de diciembre de 2026)

Una auditoría completa en frío del volumen detectó seis defectos bloqueantes
(`PCC-01` a `PCC-06`) que se resolvieron integralmente en esta revisión,
conservando la voz propia, el título (*Tiempo de Navidad: Del pesebre al
Jordán*) y los rasgos característicos de la edición de GPT (santa Isabel Ana
Seton, san Efrén y san Gregorio Nacianceno):

| Defecto detectado | Resolución aplicada |
| --- | --- |
| `PCC-01` Volumen esquemático (14 pp., ~8.153 palabras) y carencia de desarrollo teológico, histórico y rúbricas clave. | Se expandió todo el manual a una guía erudita y pastoral completa con capítulo propio para la Sagrada Familia y Santa María Madre de Dios (`45-familia-y-madre.tex`), desarrollo completo de las cuatro Misas, los Prefacios, las Bendiciones solemnes, el Segundo Domingo después de Navidad universal (OLM n. 19), el *Annuntiatio Paschae* (*Noveritis*), las costumbres hispanas del hogar y el curso diario perpetuo. |
| `PCC-02` Cero oraciones recibidas impresas en el libro. | Se añadió el apéndice `sections/92-oraciones-recibidas.tex` con doce textos latinos verificados de dominio público (*Kalenda*, *Jesu Redemptor omnium*, *A solis ortus cardine*, *Adeste, fideles*, *O magnum mysterium*, *Hodie Christus natus est*, *Salvete, flores martyrum*, *O admirabile commercium*, *Quando natus es*, *Alma Redemptoris Mater* glosada «Santa/Bondadosa Madre del Redentor» con *Post partum Virgo* y *Deus, qui salutis aeternae*, *Crudelis Herodes*, *O sola magnarum urbium*, *Hodie coelesti sponso*, *Tribus miraculis*, *Deus, qui hodierna die* y *Te Deum laudamus*), acompañados de guías temáticas en español y seguidos de los cánticos y salmos literales de Félix Torres Amat (1883-1884). |
| `PCC-03` Cero citas primarias `spanishwitness`, ausencia de `research/renderings.toml` y predominio de traducciones inglesas NPNF/ANF en `source-bindings.toml`. | Se incorporaron 53 bloques `spanishwitness` respaldados en `research/renderings.toml` (traducciones directas del latín y del griego de Padres y Doctores, prosa original de fray Luis de León y pasajes de estudio de Torres Amat), reconstruyendo `research/source-bindings.toml` con vínculos primarios verificados y atribuciones CC BY-SA 4.0 y CC0 1.0 en `99-referencias.tex`. |
| `PCC-04` Importación del *Lectionary for Mass* en inglés (nn. 510-511) en `50-enero.tex`, omisión de opciones B/C en Sagrada Familia del viernes 30 y lagunas de IGMR y confirmación del Misal 2018. | Se eliminó la remisión al *Lectionary* en inglés y se explicaron las memorias del 2 al 7 de enero desde IGMR nn. 355 b y 357-358 y el *Ordo lectionum Missae*; se detallaron las opciones B/C del viernes 30 de diciembre (OLM n. 17), IGMR nn. 68 y 355 a (vestiduras blancas el 29 de diciembre en santo Tomás Becket), la confirmación CDWDS del 1 de julio de 2016 (*Prot. n. 170/14*) y la norma exacta de la Diócesis de Honolulu (decreto del 23 de marzo de 1992). |
| `PCC-05` Referencias no reconciliadas (faltaban san Fulgencio de Ruspe y san Atanasio, *Carta a Epicteto*; sobraban citas no usadas y enlaces ingleses). | Se reconcilió `sections/99-referencias.tex` con el cuerpo: incluye a san Fulgencio y san Atanasio, retira entradas no citadas (como IGMR 54) y elimina enlaces ingleses dirigidos al lector hispano. |
| `PCC-06` Metadatos inconsistentes (`web-edition.toml` copiado de Adviento, `series-line` divergente y procedencia). | Se armonizó `series-line` en `publication.toml` (`Manual de los tiempos litúrgicos de Triptych`), se retiró la nota copiada de Adviento en `web-edition.toml` dejándola sin sellar para inspección posterior al commit, y se registró la contribución de revisión en `generation-metadata.tex` conservando intacta la contribución original de GPT-6. |

## Verificación independiente en frío V3 y pase de corrección (14 de diciembre de 2026)

Una verificación independiente en frío (`CH-01` a `CH-08`) revisó línea por línea los testigos latinos, el texto de Torres Amat, los enlaces y la higiene de citas en español, detectando ocho correcciones puntuales que se aplicaron íntegras:

| Defecto detectado | Resolución aplicada |
| --- | --- |
| `CH-01` Conclusión truncada en la colecta latina de Epifanía (`92-oraciones-recibidas.tex:303`) y mezcla de testigos en *Deus, qui salutis aeternae* (`:225`). | Se imprimió la conclusión completa gramatical de *Deus, qui hodierna die Unigenitum tuum* (`Per eumdem Dominum nostrum Jesum Christum Filium tuum, qui tecum vivit et regnat in unitate Spiritus Sancti Deus, per omnia saecula saeculorum. Amen.`) y se ajustó *Deus, qui salutis aeternae* al texto literal de Completas del *Breviarium Romanum* (Pustet, 1888, pp. 130-131), precisando la diferencia con la conclusión de Misa (*Missale Romanum*, 1862, p. 30). |
| `CH-02` Omisión del *Directorio homilético* (n. 111) en `99-referencias.tex`, rango amplio `CCC 525-537` y boletines USCCB no citados. | Se restituyó el *Directorio homilético* (2014), n. 111 (junto con su vínculo en `research/source-bindings.toml`), se acotó el Catecismo a `nn. 531-534 y 2181-2183`, se retiraron las fechas no citadas del boletín USCCB (`enero-febrero de 2018` y `noviembre de 2024`) y se mencionaron a Sedulio y Prudencio bajo el testigo de Pustet 1888. |
| `CH-03` Omisión de «oh» en Sal 66, 6 y minúscula en «SEÑOR» en Sal 97, 6 de Torres Amat. | Se restituyó exactamente `Alábente, oh Dios mio` y `SEÑOR` conforme al TSV local de Emendatio. |
| `CH-04` Enlace `.json` expuesto, licencias CC BY-SA 4.0 en inglés y falta de CC0 1.0 para Emendatio (`99-referencias.tex`). | Se sustituyó el enlace `.json` por la página legible `sophiascriptura.com/p/augustine-tractatus-epistulam-ioannis/1-1`, se cambiaron los enlaces CC BY-SA 4.0 a `/deed.es` y se añadió `bajo licencia CC0 1.0` a la transcripción de Emendatio. |
| `CH-05` Citas en español en línea con posible coincidencia literal con el *Misal Romano* / *Leccionario* reservado. | Se pasaron a exposición descriptiva en tercera persona la cláusula del Credo (`10-historia`, `20-oracion`, `30-natividad`, citando el latín *Et incarnatus est...*), la antífona *Salve, sancta Parens* (`45-familia-y-madre`) y las citas bíblicas en línea fuera de `spanishwitness` en todo el volumen. |
| `CH-06`–`CH-08` Saltos de línea de la *Kalenda*, `\def\TriptychPrintEdition{}` en `format.tex`, jerga y mayúscula de `Él`. | Se añadieron saltos `\\` a las ocho épocas de la *Kalenda*, se sustituyó `latinproper` por el entorno oficial `massbox` eliminando `\def\TriptychPrintEdition{}` de `format.tex`, se retiraron `deliberadamente`, `Lejos de ser` y las repeticiones de `luminoso`, y se unificó `Él` en minúscula (`él`) fuera de principio de oración en `10-historia.tex`. |
