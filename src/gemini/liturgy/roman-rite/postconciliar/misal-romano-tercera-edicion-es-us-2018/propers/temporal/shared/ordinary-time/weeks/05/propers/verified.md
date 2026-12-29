# Propietario verificado del formulario del Misal — V Domingo del Tiempo Ordinario (`PC-S31`, Semana V)

- **Identificador del formulario compartido:** `weeks/05` (`PC-S31`, clave del calendario `ot-5`, registro `pc-s31`; propietario computable del Tiempo Ordinario `31 - 26 = 05` conforme a `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para las diócesis de los Estados Unidos, 2018 [`roman-missal-es-us-2018`])
- **Título litúrgico:** *Dominica V per annum* / **V Domingo del Tiempo Ordinario** (la página web de la USCCB *Lecturas del día* para el 7 de febrero de 2027 titula también *V Domingo Ordinario*)
- **Grado litúrgico:** Domingo del Tiempo Ordinario — Tabla de los días litúrgicos, Parte II, n. 6 (NUALC nn. 4, 43–44, 59). Solo cede ante solemnidades y fiestas del Señor (Parte I, nn. 1–4; Parte II, n. 5); no coincide ninguna memoria del Calendario General ni del Propio de los Estados Unidos el 7 de febrero.
- **Color litúrgico:** Verde (domingos del Tiempo Ordinario; límite local: IGMR 346 no está extraído literalmente en `src/sources/`).
- **Uso compartido por ciclos:** Formulario único del Misal compartido en los años A, B y C (`PC-S31-A`, `PC-S31-B`, `PC-S31-C`) y disponible para las ferias de la Semana V conforme a las rúbricas del Tiempo Ordinario. Las lecturas propias de cada ciclo (*Ordo lectionum Missae* nn. 73–75), la resolución de fechas civiles y la consulta de las lecturas del día pertenecen exclusivamente a cada hoja fechada consumidora (`propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-{a,b,c}`).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-28 (límites de colación local establecidos estrictamente sobre testigos registrados en `src/sources/`).

---

## 1. Elementos propios del Misal, íncipits y régimen de derechos

- **Antífona de entrada — íncipit sin colación textual *Venite, adoremus Deum* (`Sal 94 [95], 6–7`):**
  *(Redacción exacta latina del Misal 2002/2008 y española del Misal Romano 2018 sin colacionar / retenidas en `propers.yaml`; para estudio bíblico en español se usa Torres Amat con el aviso de texto de estudio.)*
- **Acto penitencial / Aspersión:** Elección abierta en domingo (fórmulas A/B/C o rito dominical de bendición y aspersión del agua, IGMR 51).
- **Gloria:** **Obligatorio** (domingo fuera de Adviento y Cuaresma; IGMR 53).
- **Oración colecta — testigo latino de dominio público colacionado *Familiam tuam, quaesumus, Domine* (Pustet 1862 p. 42 / artefacto p. 128, *Dominica V post Epiphaniam*, Oratio):**
  `Familiam tuam, quaesumus, Domine, continua pietate custodi, ut, quae in sola spe gratiae caelestis innititur, tua semper protectione muniatur. Per Dominum.`
  *(Conclusión larga regida por IGMR 54; se presenta el latín con descripción española original, sin traducir para la oración vocal ni reproducir el Misal Romano español.)*
- **Profesión de fe (Credo):** **Obligatorio** (domingo; IGMR 68). **Secuencia:** No aplicable (IGMR 64).
- **Oración sobre las ofrendas — reconstrucción latina de estudio sobre fuente histórica *Domine Deus noster, qui has potius creaturas* (`ot-5-complete-la`, Sacramentario Gelasiano Antiguo, Wilson 1894 p. 37 / AP130; conclusión breve y respuesta Lasance 1945 p. 217):**
  `Domine Deus noster, qui has potius creaturas ad fragilitatis nostrae subsidium condidisti, tribue, quaesumus, ut etiam aeternitatis nobis fiant sacramentum. Per Christum Dominum nostrum. R. Amen.`
  *(Conclusión breve regida por IGMR 77; reconstrucción latina de estudio con adaptaciones convencionales revisadas sobre una oración histórica íntegra — NO es texto oficial del Misal ni autoriza uso litúrgico; redacción española del Misal retenida.)*
- **Prefacio y Plegaria Eucarística:** Uno de los ocho **Prefacios de los domingos del Tiempo Ordinario** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; textos latinos de 2008 y españoles de 2018 retenidos), con elección libre entre las Plegarias Eucarísticas I, II, III o IV (la Plegaria IV conserva su propio prefacio invariable, IGMR 365 d).
- **Antífona de la Comunión (dos alternativas separadas por *Vel*, rúbrica 6 del Tiempo Ordinario; AMBAS colacionadas en latín de dominio público frente al Misal digital de 2002 p. 272; redacción española del Misal 2018 retenida):**
  - *Opción 1 (`psalm-107-8-9`, Desclée 1889 p. 173* / PDF p. 909, 19 de julio, san Vicente de Paúl, `Sal 106 [107], 8–9`):*
    `Confiteantur Domino misericordiae eius, et mirabilia eius filiis hominum, quia satiavit animam inanem, et animam esurientem satiavit bonis.`
  - *Opción 2 (`matthew-5-5-6`, Vulgata Clementina `Mt 5, 5–6`, TSV 96–97):*
    `Beati qui lugent: quoniam ipsi consolabuntur. Beati qui esuriunt et sitiunt justitiam: quoniam ipsi saturabuntur.`
  *(Conforme a la rúbrica 6 del Tiempo Ordinario, puede elegirse cualquiera de las dos, prefiriendo la que armoniza con el Evangelio de la Misa. Estudio bíblico en español mediante Torres Amat con aviso.)*
- **Oración después de la Comunión — cuerpo latino retenido por derechos (`body_status = "removed"`, `rights-withheld`); solo íncipit:**
  *Deus, qui nos de uno pane*
  *(Conclusión breve regida por IGMR 89; no se reproduce ni reconstruye el cuerpo latino moderno ni la redacción española del Misal Romano 2018.)*
- **Bendición final:** Bendición ordinaria o bendición solemne / oración sobre el pueblo del Tiempo Ordinario (IGMR 90).

---

## 2. Límites abiertos de colación

1. Sin ejemplar local del *Misal Romano* español (2018) ni del impreso latino de 2008; los testigos latinos de dominio público establecen la coincidencia con la reproducción digital de 2002 sin autenticar independientemente la reimpresión de 2008.
2. La Antífona de entrada (*Venite, adoremus Deum*) permanece sin colación textual del Misal; la Oración después de la Comunión (*Deus, qui nos de uno pane*) figura con `body_status = "removed"` (`rights-withheld`), conservando solo el íncipit.
3. El texto latino de la Oración sobre las ofrendas es una reconstrucción de estudio sobre Wilson 1894 (`ot-5-complete-la`), no una transcripción autenticada del Misal 2002/2008.
4. Permanecen retenidos los textos exactos de los Prefacios dominicales del Tiempo Ordinario I–VIII y los números IGMR 66, 305, 313 y 346.
