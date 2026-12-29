# Propietario verificado del formulario del Misal — III Domingo del Tiempo Ordinario (`PC-S29`, Semana III)

- **Identificador del formulario compartido:** `weeks/03` (`PC-S29`, clave del calendario `ot-3`, registro `pc-s29`; propietario computable del Tiempo Ordinario `29 - 26 = 03` conforme a `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para las diócesis de los Estados Unidos, 2018 [`roman-missal-es-us-2018`])
- **Título litúrgico:** *Dominica III per annum* / **III Domingo del Tiempo Ordinario** (la página web de la USCCB *Lecturas del día* para el 24 de enero de 2027 titula también *III Domingo Ordinario*)
- **Grado litúrgico:** Domingo del Tiempo Ordinario — Tabla de los días litúrgicos, Parte II, n. 6 (NUALC nn. 4, 43–44, 59). Solo cede ante solemnidades y fiestas del Señor (Parte I, nn. 1–4; Parte II, n. 5); prevalece sobre memorias obligatorias y libres del Calendario General y Propio (incluida la memoria de san Francisco de Sales, obispo y doctor de la Iglesia, el 24 de enero).
- **Color litúrgico:** Verde (domingos del Tiempo Ordinario; límite local: IGMR 346 no está extraído literalmente en `src/sources/`).
- **Uso compartido por ciclos:** Formulario único del Misal compartido en los años A, B y C (`PC-S29-A`, `PC-S29-B`, `PC-S29-C`) y disponible para las ferias de la Semana III conforme a las rúbricas del Tiempo Ordinario. Las lecturas propias de cada ciclo (*Ordo lectionum Missae* nn. 67–69), la resolución de fechas civiles y la consulta de las lecturas del día pertenecen exclusivamente a cada hoja fechada consumidora (`propers/temporal/pc-s29-third-sunday-in-ordinary-time-year-{a,b,c}`).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-28 (límites de colación local establecidos estrictamente sobre testigos registrados en `src/sources/`).

---

## 1. Elementos propios del Misal, íncipits y régimen de derechos

- **Antífona de entrada — íncipit sin colación textual *Cantate Domino canticum novum* (`Sal 95 [96], 1. 6`):**
  *(Redacción exacta latina del Misal 2002/2008 y española del Misal Romano 2018 sin colacionar / retenidas en `propers.yaml`; para estudio bíblico en español se usa Torres Amat con el aviso de texto de estudio.)*
- **Acto penitencial / Aspersión:** Elección abierta en domingo (fórmulas A/B/C o rito dominical de bendición y aspersión del agua, IGMR 51).
- **Gloria:** **Obligatorio** (domingo fuera de Adviento y Cuaresma; IGMR 53).
- **Oración colecta — testigo latino de dominio público colacionado *Omnipotens sempiterne Deus, dirige actus nostros* (Pustet 1862 p. 27 / artefacto p. 113, *Dominica infra Octavam Nativitatis Domini*, Oratio; conclusión Pustet 1862 p. 55 / AP141):**
  `Omnipotens sempiterne Deus, dirige actus nostros in beneplacito tuo, ut in nomine dilecti Filii tui mereamur bonis operibus abundare. Per Dominum.`
  *(Conclusión larga regida por IGMR 54; se presenta el latín con descripción española original, sin traducir para la oración vocal ni reproducir el Misal Romano español.)*
- **Profesión de fe (Credo):** **Obligatorio** (domingo; IGMR 68). **Secuencia:** No aplicable (IGMR 64).
- **Oración sobre las ofrendas — reconstrucción latina de estudio sobre fuente histórica *Munera nostra, Domine, suscipe placatus* (`ot-3-complete-la`, Sacramentario Veronense, Feltoe 1896 p. 68 / AP92; conclusión breve y respuesta Lasance 1945 p. 217):**
  `Munera nostra, Domine, suscipe placatus, quae sanctificando nobis, quaesumus, salutaria fore concede. Per Christum Dominum nostrum. R. Amen.`
  *(Conclusión breve regida por IGMR 77; reconstrucción latina de estudio con adaptaciones convencionales revisadas sobre una oración histórica íntegra — NO es texto oficial del Misal ni autoriza uso litúrgico; redacción española del Misal retenida.)*
- **Prefacio y Plegaria Eucarística:** Uno de los ocho **Prefacios de los domingos del Tiempo Ordinario** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; textos latinos de 2008 y españoles de 2018 retenidos), con elección libre entre las Plegarias Eucarísticas I, II, III o IV (la Plegaria IV conserva su propio prefacio invariable, IGMR 365 d).
- **Antífona de la Comunión (dos alternativas separadas por *Vel*, rúbrica 6 del Tiempo Ordinario, confirmadas estructuralmente en el Misal digital de 2002 p. 270; redacción exacta latina y española sin colacionar / retenida):**
  - *Opción 1 (`psalm-34-6`):* íncipit *Accedite ad Dominum* (`Sal 33 [34], 6`).
  - *Opción 2 (`john-8-12`):* íncipit *Ego sum lux mundi* (`Jn 8, 12`).
  *(Conforme a la rúbrica 6 del Tiempo Ordinario, puede elegirse cualquiera de las dos, prefiriendo la que armoniza con el Evangelio de la Misa. Estudio bíblico en español mediante Torres Amat con aviso.)*
- **Oración después de la Comunión — testigo latino de dominio público colacionado *Praesta nobis, quaesumus, omnipotens Deus* (Pustet 1862 p. 284 / artefacto p. 370, *Dominica II post Pascha*, Postcommunio; conclusión breve Pustet 1862 p. 180):**
  `Praesta nobis, quaesumus, omnipotens Deus, ut, vivificationis tuae gratiam consequentes, in tuo semper munere gloriemur. Per Christum.`
  *(Conclusión breve regida por IGMR 89; redacción española del Misal retenida.)*
- **Bendición final:** Bendición ordinaria o bendición solemne / oración sobre el pueblo del Tiempo Ordinario (IGMR 90).

---

## 2. Límites abiertos de colación

1. Sin ejemplar local del *Misal Romano* español (2018) ni del impreso latino de 2008; los testigos latinos de dominio público establecen la coincidencia con la reproducción digital de 2002 sin autenticar independientemente la reimpresión de 2008.
2. La Antífona de entrada (*Cantate Domino canticum novum*) y las dos alternativas de la Antífona de la Comunión (*Accedite ad Dominum* y *Ego sum lux mundi*) permanecen sin colación textual del Misal más allá de la confirmación estructural en la p. 270 de la reproducción digital de 2002.
3. El texto latino de la Oración sobre las ofrendas es una reconstrucción de estudio sobre Feltoe 1896 (`ot-3-complete-la`), no una transcripción autenticada del Misal 2002/2008.
4. Permanecen retenidos los textos exactos de los Prefacios dominicales del Tiempo Ordinario I–VIII y los números IGMR 66, 305, 313 y 346.
