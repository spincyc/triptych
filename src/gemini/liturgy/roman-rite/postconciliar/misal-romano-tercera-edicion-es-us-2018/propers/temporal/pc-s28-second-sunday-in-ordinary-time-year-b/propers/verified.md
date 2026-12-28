# Verificación de composición del objetivo — II Domingo del Tiempo Ordinario (Año B) (`PC-S28-B`)

- **Identidad de registro:** `PC-S28-B` (padre `PC-S28`, slug `pc-s28-second-sunday-in-ordinary-time-year-b`)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/ordinary-time/weeks/02/propers/verified.md`](../../shared/ordinary-time/weeks/02/propers/verified.md) (`weeks/02`, computable `28 - 26 = 02`) — **único propietario de la colación del Misal para el II Domingo del Tiempo Ordinario, de sus testigos latinos históricos, localizadores de página y artefacto, cuerpos latinos colacionados, régimen de derechos y límites abiertos de colación**. Esta hoja referencia a dicho propietario y no duplica su evidencia ni su cuadro de colación del Misal.
- **Registro de ocurrencia fechada:** [`instance/manifest.md`](../instance/manifest.md) y [`propers/registry/occurrences-2027.md`](../../../registry/occurrences-2027.md) (domingo `2027-01-17`, Domingo del Tiempo Ordinario, Tabla Parte II n. 6, NUALC nn. 4, 43–44, 59; omite sin conmemoración la memoria obligatoria de san Antonio, abad; Año litúrgico 2026–2027 / Ciclo dominical B / Ciclo ferial I).
- **Localizador del Leccionario:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 65** (*Dominica II per annum*, Año B); en las diócesis de los Estados Unidos se emplea un *Leccionario* en español aprobado por una conferencia episcopal y confirmado por la Sede Apostólica (habitualmente el de México, CEM/CEPL, utilizado con permiso en la USCCB bajo **n. 65**, <https://bible.usccb.org/es/bible/lecturas/011727.cfm>, con el aviso de que por motivos de permisos de impresión los salmos responsoriales publicados corresponden a dicho texto y una parroquia puede proclamar otro aprobado).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-28

---

## 1. Colación del Leccionario (`OLM 1981` n. 65 / Leccionario n. 65) y auditoría textual

Verificado directamente en `src/sources/calendars/postconciliar/propers.yaml` (`ot-2`, `pc-s28`, Año B), en USCCB *Liturgical Calendar 2027* (`ordinary-time-week-numbering`, `principal-celebrations-and-cycles`) y corroborado en español para la ocurrencia exacta del domingo 17 de enero de 2027 mediante el registro de metadatos `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2027-01-17.lectionary-65-5b97d8b8` (SHA-256 `5b97d8b86f89a083fb12a7f9815b322fad53789577dd88894eadfe4f41aaa85b`; metadatos solamente; cuerpo restringido no retenido ni reproducido).

### Estructura de doble vía del Tiempo Ordinario en el Año B
Conforme al *Ordo Lectionum Missae*, las cinco unidades propias de la Liturgia de la Palabra combinan dos cursos distintos que no deben fundirse artificialmente:
1. **Curso armonizado temáticamente:** `1 Sam 3, 3b-10. 19` (Primera lectura) y `Jn 1, 35-42` (Evangelio de vocación, preservado en el II Domingo del Tiempo Ordinario como puente desde la manifestación epifánica antes de abrir el curso semicontinuo de san Marcos en el Domingo III), acompañados por el `Sal 40 (39)` en respuesta a la Primera lectura y la Aclamación `Cf. Jn 1, 41. 17b` en el umbral del Evangelio.
2. **Curso semicontinuo independiente:** `1 Cor 6, 13c-15a. 17-20` (Segunda lectura), que inicia en el Año B la serie apostólica semicontinua de la Primera Carta a los Corintios (Domingos II–V), sin depender redaccionalmente de la Primera lectura ni del Evangelio, aunque la teología católica perciba convergencias reales en torno al cuerpo ofrecido al Señor.

| Clave de elemento | Función y clasificación | Cita OLM 1981 / Leccionario n. 65 | Auditoría de versificación, controles griegos/latinos y notas sobre Torres Amat |
| :--- | :--- | :--- | :--- |
| `first-reading` | Primera lectura (armonizada con el Evangelio) | `1 Sam 3, 3b-10. 19` (omite vv. 1–3a y vv. 11–18) | Verificado en *Vulgata Clementina* (`1 Reyes 3`), *Septuaginta* de Swete (`1 Reinos 3`, `tlg0527.tlg011`) y Torres Amat (`09-1-samuel.tsv`). Variante textual central en v. 3: Vulgata `antequam extingueretur` («antes que se apagase») frente a Swete LXX `πρὶν ἐπισκευασθῆναι` («antes de ser aderezada/preparada», y Teodoreto `κατασκευασθῆναι`). En v. 10, tanto la Vulgata (`et vocavit, sicut vocaverat secundo`, «como las otras veces» en Torres Amat) como Swete LXX (`καὶ ἐκάλεσεν αὐτὸν ὡς ἅπαξ καὶ ἅπαξ`) conservan la fórmula «como las veces anteriores»; lo que omite Swete LXX en v. 10 es únicamente la repetición doble del vocativo `Σαμουὴλ Σαμουήλ` (ya duplicada en los vv. 4 y 6). En v. 19, Swete coincide con la Vulgata (`καὶ οὐκ ἔπεσεν ἀπὸ πάντων τῶν λόγων αὐτοῦ ἐπὶ τὴν γῆν`). Adiciones explicativas de Torres Amat frente a la Vulgata: «junto á él» y «ó candelero de oro» (v. 3), «la voz del Señor» (v. 7), «oh Señor» y «su aposento» (v. 9), «predicciones» por *verbis* (v. 19). |
| `responsorial-psalm` | Salmo responsorial (respuesta a la Primera lectura) | Hebreo / `propers.yaml`: `Sal 40, 2. 4ab. 7-8a. 8b-9. 10`; Vulgata / LXX: `Sal 39` | Verificado en `propers.yaml`, *Vulgata Clementina* (`Sal 39`), Swete LXX (`tlg0527.tlg027`) y Torres Amat (`21-salmos.tsv`). Diferencia de 1 salmo entre la numeración hebrea del Leccionario (`Sal 40`) y la Vulgata/LXX/Torres Amat (`Sal 39`), sin desfase de versículo porque ambas numeraciones cuentan la inscripción inicial como v. 1; solo varía la división interna de las cláusulas (`7-8a. 8b-9. 10` en hebreo frente a los vv. `7–10` de la Vulgata/Torres Amat). Cruce textual célebre en v. 7: hebreo y Vulgata leen `aures autem perfecisti mihi` («mas tú me has formado oídos» / «oídos me perfeccionaste»), mientras Swete LXX (`σῶμα δὲ κατηρτίσω μοι`, citado en `Heb 10, 5`, san Ambrosio y san Agustín) lee «me formaste un cuerpo» (`corpus autem perfecisti mihi`), armonizado por san Roberto Belarmino (`1874-paris-vives`) mediante sinécdoque de la parte por el todo. Aclaraciones de Torres Amat frente a la Vulgata: «Con ansia suma» y «por fin inclinó á mí sus oidos» por *intendit mihi* (v. 2), «de la Ley» (v. 8), «siempre» (v. 9), «ó asamblea» (v. 10). El estribillo proclamado debe consultarse en el *Leccionario* parroquial bajo el aviso de la USCCB. |
| `second-reading` | Segunda lectura (curso semicontinuo independiente) | `1 Cor 6, 13c-15a. 17-20` (omite vv. 12–13ab, 15b–16) | Verificado en Robinson–Pierpont griego (`1CO.csv`), *Vulgata Clementina* y Torres Amat (`53-1-corintios.tsv`). Dos puntos textuales: (1) la omisión de vv. 15b–16 evita la alusión a la prostituta pero mantiene el contraste implícito en v. 17 (`qui autem adhaeret Domino unus spiritus est`); (2) en v. 20, el texto griego bizantino (y Crisóstomo / Teodoreto) añade `καὶ ἐν τῷ πνεύματι ὑμῶν, ἅτινά ἐστιν τοῦ θεοῦ`, mientras la Vulgata y Torres Amat añaden el verbo `et portate` (`glorificate, et portate Deum in corpore vestro`; «glorificad y llevad siempre á Dios en vuestro cuerpo»). Glosas de Torres Amat: «para gloria de» (v. 13, conservando «de el Señor»), «nuestra cabeza» (v. 15), «siempre» (v. 20). |
| `gospel-acclamation` | Aclamación antes del Evangelio | `Cf. Jn 1, 41. 17b` | Composición aclamatoria del Leccionario que enlaza la confesión mesiánica de Andrés (`Jn 1, 41`) con la plenitud de la gracia y la verdad venidas por Jesucristo (`Jn 1, 17b`). Verificado en Robinson–Pierpont (`JOH.csv`), Vulgata y Torres Amat (`50-juan.tsv`). |
| `gospel` | Evangelio (puente epifánico / vocación, Año B) | `Jn 1, 35-42` | Verificado en Robinson–Pierpont (`JOH.csv`), Vulgata y Torres Amat (`50-juan.tsv`). Tres variantes notables: (1) v. 39 griego bizantino/Vulgata `ἴδετε` / `videte` («venid y ved») frente al futuro crítico `ὄψεσθε` («verán»); (2) v. 41 griego `πρῶτον` («primero») frente a la variante `πρῶτος` («el primero»); (3) v. 42 griego bizantino/Vulgata `Ἰωνᾶ` / `Iona` («hijo de Jonás», comentado por Cirilo y Crisóstomo) frente al texto crítico `Ἰωάννου` («hijo de Juan», anotado ya por Torres Amat con la glosa «ó Juan» y «ó piedra»). |

---

## 2. Unidades propias del Misal (delegadas íntegramente a `weeks/02`)

Toda la colación del Misal, íncipits, cuerpos latinos históricos, localizadores de página y artefacto, conclusiones (IGMR 54, 77, 89), opciones de Prefacio dominical (I–VIII) acopladas con las Plegarias Eucarísticas I–IV (IGMR 365 a–d), la rúbrica *Vel* de las dos alternativas de la Antífona de la Comunión y todos los límites abiertos de colación y derechos pertenecen exclusivamente a [`../../shared/ordinary-time/weeks/02/propers/verified.md`](../../shared/ordinary-time/weeks/02/propers/verified.md):
- `entrance-antiphon` (íncipit *Omnis terra adoret te*, `Sal 66 [65], 4`, con la invocación litúrgica *Altissime* atestiguada por san Hilario, san Agustín y Teodoreto, ausente de la Vulgata Clementina, de Torres Amat y del Códice Vaticano de Swete).
- `collect` (íncipit *Omnipotens sempiterne Deus, qui caelestia*; conclusión larga IGMR 54).
- `prayer-over-the-offerings` (íncipit *Concede nobis, quaesumus*; conclusión breve IGMR 77; cláusula central citada en IGMR Proemio n. 2).
- `preface-ordinary-time-sundays` (Prefacios de los domingos del Tiempo Ordinario I–VIII, IGMR 365 a–d).
- `communion-antiphon-psalm-23` (íncipit *Parasti in conspectu meo mensam*, `Sal 23 [22], 5`) y `communion-antiphon-1-john-4` (íncipit *Nos cognovimus et credidimus*, `1 Jn 4, 16`), bajo la rúbrica *Vel* de elección pastoral.
- `prayer-after-communion` (íncipit *Spiritum nobis*; conclusión breve IGMR 89).

---

## 3. Identificadores semánticos sincronizados de variantes (domingo 17 de enero de 2027)

Los mismos seis identificadores rigen `instance/manifest.md`, este archivo y `sections/80-resolucion-liturgica.tex`:
- `br-st-anthony-omitted`
- `br-opening-sprinkling`
- `br-entrance-communion-chants`
- `br-communion-antiphon-vel`
- `br-preface-ep-coupling`
- `br-final-blessing`
