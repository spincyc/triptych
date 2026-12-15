# Revisión ciega independiente y resolución — Cómo se compone la Misa (es-US)

- **Documento:** `liturgy/roman-rite/1962/es-us/reference/assembling-the-mass`
- **Proveedor:** `gemini`
- **Fecha de revisión ciega y remediación:** 2026-12-15
- **Dictamen inicial de la revisión ciega:** `BLOCKING REMEDIATIONS REQUIRED` (8 hallazgos bloqueantes `B1`–`B8` y 4 grupos de pulido `P1`–`P4`)
- **Resolución:** Los 8 hallazgos bloqueantes y los 4 grupos de pulido fueron remediados por completo en todas las secciones `.tex` y los registros sincronizados de `research/`; todos los controles (`document-schema`, `check-generation-metadata`, `check-content-preflight`, `print-document build`, auditoría web HTML/Markdown y `check-web-edition`) fueron re-ejecutados tras los cambios.

---

## Hallazgos bloqueantes (`B1`–`B8`)

| ID | Hallazgo forense | Remediación aplicada | Archivos modificados |
|---|---|---|---|
| **B1** | Página errónea de Lasance (`p. 1114` = 20 de julio, san Jerónimo Emiliano, en vez de **`p. 1751`**) y atribución no atestiguada a Lasance de la aprobación de Pío IX en 1847; citas inglesas en prosa del cuerpo (`02:72`, `07:41`). | Verificadas las líneas 187870–187873 de Lasance 1945 (`p. 1751`): se corrigió la referencia a `p. 1751`, se suprimió la mención no atestiguada de 1847 en la atribución a Lasance y se retiró la cita del título inglés del cuerpo hacia el Apéndice A y *Referencias*. | `02`, `07`, `90`, `edition-manifest.md`, `rubric-index.md`, `worked-cases.md`, `source-audit.md`, `source-bindings.toml` |
| **B2** | Página errónea de la Misa ferial del Primer Domingo después de Pentecostés (`p. 375` = Corpus Christi en vez de **`pp. 373–374`**). | Sustituido `p.~375` por **`pp.~373--374`** en todas las menciones. | `02`, `05`, `rubric-index.md` |
| **B3** | Confusión de Misas de réquiem de II clase (`RGMR 410–414`) con la exequial diferida (`RGMR 408`, que es de I clase) y frase imprecisa «domingos de precepto» en vez de todos los domingos (`RGMR 411 b`). | Trasladada la Misa exequial diferida (`RGMR 408`) a la fila de **I clase**; reescrita la fila de **II clase** con los tres supuestos exactos de `RGMR 410 a–c` (*pro die obitus* `412`, noticia de muerte `413`, sepultura definitiva `414`) y la prohibición exacta `RGMR 411 b` («Prohibida en todos los días litúrgicos de I clase y en todos los domingos»). | `05`, `rubric-index.md` |
| **B4** | Solemnidades externas (`RGMR 356–361`): no se distinguían las concedidas *ipso iure* (`RGMR 358`) de las de indulto (`RGMR 357, 361`), y se hablaba de «o más si lo concede un indulto» contra el tope estricto de nunca más de dos Misas (`RGMR 360–361`). | Distinguidas expresamente las solemnidades externas *ipso iure* (`RGMR 358`) de las que requieren derecho particular o indulto (`RGMR 357, 361`, como Corpus Christi), fijado el límite máximo estricto de **nunca más de dos Misas** (`RGMR 360–361`), y restringida la nota del Caso 7 específicamente a la solemnidad externa de Corpus Christi. | `05`, `07`, `rubric-index.md`, `worked-cases.md` |
| **B5** | Recuento incompleto de Prefacios universales (`15` en vez de **`16`**, omitiendo la Misa Crismal `RGMR 488` de la tabla principal) y omisión del pasaje `praefationes` y del alcance exacto de 11 Prefacios de `ordinary-1962-rubrics-latin-20261114`. | Corregido el recuento a **dieciséis Prefacios universales** (`RGMR 484–499`), añadida la Misa Crismal (`RGMR 488`, tono solemne únicamente) como fila #5, incorporado el vínculo #44 `passage.catholic-church.missale-romanum.vatican-typica-1962.praefationes` (total 72 vínculos) y declarado el alcance exacto de 11 Prefacios de `ordinary-1962-rubrics-latin-20261114`. | `06`, `scope.md`, `edition-manifest.md`, `rubric-index.md`, `source-audit.md`, `source-bindings.toml` |
| **B6** | Ambigüedad en la excepción de la capa pluvial de `RG 137` (podía leerse como aplicable a la Misa). | Verificado directamente el texto de microfilm de `RG 137` (`rubricae-generales-n-137.txt`): aclarado que la excepción sin capa pluvial atañe **únicamente a las bendiciones al altar y a las procesiones**, no a la Misa. | `06`, `rubric-index.md` |
| **B7** | Calco litúrgico del inglés «Domingo Bajo» (*Low Sunday*) en `02:14`. | Sustituido por la denominación española tradicional **Domingo de Quasimodo** (`Domingo de Quasimodo o primer domingo después de Pascua, RG~11\,e`). | `02` |
| **B8** | Fechas `verified_on = "2026-12-14"` sobreestimadas en pasajes restringidos sin bytes locales o de PDF remotos no re-hidratados, y falta de constancia en `source-audit.md` sobre la limitación ABBYY-OCR de `vatican-ocr-pdf-c734079d` y el idioma/bytes de los tres controles curiales. | Restauradas las fechas exactas `verified_on` de la biblioteca en los pasajes remotos y de microfilm; degradados a `["cataloged", "acquired"]` los cuatro registros restringidos sin bytes (`p-873`, `Universae Ecclesiae`, `Responsa` 2021, `Rescriptum` 2023) y `cmaa-facsimile-pdf`; reservado `verified_on = "2026-12-14"` solo a los dos artefactos UTF-8 locales inspeccionados en esta sesión (`ordinary-1962-rubrics-latin-20261114` y `lasance`); añadidas ambas declaraciones técnicas en `source-audit.md`. | `source-bindings.toml`, `source-audit.md` |

---

## Grupos de pulido aplicados (`P1`–`P4`)

| Grupo | Mejoras aplicadas | Archivos modificados |
|---|---|---|
| **P1** | Retiradas las citas bibliográficas inglesas en el cuerpo de la prosa (`06:78` Lasance, `06:120` Murphy p. 192), reservándolas limpiamente al Apéndice A y *Referencias*. | `06` |
| **P2** | Suavizada la terminología interna de derechos en `90` («rúbricas restringidas», «límites de redistribución no liberados») y `99` («derechos no resueltos») hacia prosa editorial española natural («derechos reservados de la Santa Sede»). | `90`, `99` |
| **P3** | Precisiones rubricales menores: `RGMR 464` en lugar de `461` para la votiva privada por difuntos en réquiem cotidiano (`05`, `07`, `rubric-index.md`, `worked-cases.md`); precisión de `RGMR 378--381` sobre conmemoración y traslado de la Misa nupcial (`05`); `domingos II--VI después de Epifanía` en Prefacio de la Trinidad (`06`); `nn.~81 y~83` de *De musica sacra* al cubrir Adviento y Cuaresma (`06`, `08`, `90`, `99`); «Cinco grupos de celebraciones especiales» (`02`); inclusión de «lunes o martes» en el desfase de Témporas de septiembre (`02`); segundo supuesto de omisión de vigilias de `RG 33` cuando su fiesta se traslada o reduce a conmemoración (`02`); inclusión de `RG 112 c` (*de Tempore* excluye otro *de Tempore*, `04`); separación limpia de los cinco incisos exactos de `RGMR 475 a--e` frente a la nota de indulto/rúbrica particular (`06`). | `02`, `04`, `05`, `06`, `07`, `08`, `90`, `99`, `rubric-index.md`, `worked-cases.md` |
| **P4** | Glosas españolas breves en primera aparición para *Rubricae generales* / *RGMR* / *RGBR*, *Asperges*, *Vidi aquam*, *Ordo*, *dona eis requiem / sempiternam*; expansión completa de las abreviaturas latinas (`Sanctissimo`, `Domino Nostro`, `Sanctissima`, `Beata`, `Sancto`) en la tabla de los dieciséis Prefacios (`06`); suavizado `Los diez casos de la sección~7` en `90`. | `01`, `02`, `06`, `90` |

---

## Verificación posterior a la remediación

- **PDF impreso (`tools/print-document build`):** `35` páginas carta (`assembling-the-mass--f943c02046e6a89d.pdf`), `0` advertencias de LaTeX, `0` líneas *Overfull*, `0` caracteres faltantes, `0` páginas finales solo de derechos (la p. 35 combina las siete referencias finales con el colofón).
- **Extensión:** `841` líneas TeX totales (`760` líneas en `sections/*.tex`), `22338` palabras renderizadas en Markdown, `0` bloques `spanishwitness`.
- **Vínculos bibliográficos:** `72` vínculos válidos (`63` latinos, multilingües o en español oficial de la Santa Sede; `14` fuentes restringidas, `0` reproducidas).
- **Edición web:** `54` encabezados, `7` tablas, `10/10` enlaces internos resueltos, `0` macros TeX crudas, `0` encabezados de tabla vacíos, SHA-256 Markdown `b28edaaabb893ada0b6bddee9a64be1be162e0cfa7ceae81374e209495fddecd`.
- **Controles con código de salida `0`:** `document-schema check` (fuente y contenido), `check-generation-metadata`, `check-web-edition`, `check-content-preflight` y `print-document build`.
