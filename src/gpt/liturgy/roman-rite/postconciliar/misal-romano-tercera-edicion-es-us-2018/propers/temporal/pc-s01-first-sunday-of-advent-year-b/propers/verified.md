# Composición de PC-S01-B

I Domingo de Adviento, 29 de noviembre de 2026. Identidad y calendario en [la ficha de la celebración](../instance/manifest.md). Fuente única de las oraciones y antífonas en `src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`. Registro de la edición en `../../../registry/`. Examen original del 13 de diciembre de 2026; ampliación de aparato litúrgico y control de fuentes en revisión posterior.

| Clave | Parte | Identificación |
| --- | --- | --- |
| entrance | Antífona de entrada | Cf. Sal 24 (25), 1-3 |
| collect | Oración colecta | *Da, quaesumus, omnipotens Deus* |
| first-reading | Primera lectura | Is 63, 16b-17. 19b y 64, 2b-7 |
| psalm | Salmo responsorial | Sal 79 (80), 2ac y 3b. 15-16. 18-19. Respuesta del v. 4 |
| second-reading | Segunda lectura | 1 Cor 1, 3-9 |
| acclamation | Aclamación antes del Evangelio | Sal 84 (85), 8 |
| gospel | Evangelio | Mc 13, 33-37 |
| offerings | Oración sobre las ofrendas | *Suscipe, quaesumus, Domine* |
| preface | Prefacio I de Adviento | Las dos venidas de Cristo |
| communion | Antífona de la Comunión | Sal 84 (85), 13 |
| after-communion | Oración después de la Comunión | *Prosint nobis* |
| advent-blessing | Bendición solemne de Adviento | Facultativa (*Benedictiones sollemnes* I.1) |

## Control normativo, lecturas y decisiones

- **Edición y vigencia en Estados Unidos:** *Misal Romano*, tercera edición para las diócesis de Estados Unidos (confirmado por la Congregación para el Culto Divino y la Disciplina de los Sacramentos el 1 de julio de 2016, Prot. n. 170/14; de uso obligatorio desde el 2 de diciembre de 2018) y *Leccionario* de la Conferencia del Episcopado Mexicano (5.ª edición, 2004), aprobado para el uso litúrgico en español en Estados Unidos.
- **Testigo típico latino y revisión de 2008:** *Missale Romanum*, *editio typica tertia* (2002), *Dominica I Adventus* (pp. 82–83 del PDF), *Praefatio I de Adventu* (p. 311 del PDF) y *Benedictiones sollemnes* I.1; cotejado con *Notitiae* 44 (2008), nn. 503–504, pp. 367–387 (en particular pp. 371–372 sobre el *Ordo Missae* de la *reimpressio emendata*, sin modificación de las oraciones propias del I Domingo de Adviento).
- **Precedencia y normas litúrgicas:** *Normas universales sobre el Año litúrgico y sobre el Calendario* (NUALC), tabla de días litúrgicos I.2 (domingo de Adviento, que prevalece sobre cualquier memoria o fiesta); *Instrucción General del Misal Romano* (IGMR; en la edición de la Santa Sede de 2003, *Ordenación General del Misal Romano*, OGMR), nn. 48, 51, 53, 61, 68, 74, 87, 346d y **365d**; *Ordo Lectionum Missae* (OLM, 2.ª edición típica, 1981), *Praenotanda* n. 93, n.º 2 (ciclo B) y nn. 173–174 (salmos estacionales de Adviento); repertorio gregoriano del *Graduale Romanum* (1979) y *Ordo Cantus Missae* para los cantos propios en latín.
- **Lecturas y salmo responsorial:** [Conferencia de Obispos Católicos de Estados Unidos, lecturas del día](https://bible.usccb.org/es/bible/lecturas/112926.cfm), *Leccionario*, n.º 2. El texto bíblico y los salmos del *Leccionario* mexicano están reservados; aquí solo se usan sus límites y el enlace. Además, la página diaria en español de la USCCB advierte que el texto del salmo responsorial publicado allí procede de la traducción de la Conferencia del Episcopado Mexicano y puede diferir del salterio cantado en diversas parroquias de Estados Unidos.
- **Texto de estudio:** Las citas bíblicas del estudio proceden de la *Sagrada Biblia* de Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884), transcripción de Emendatio (CC0 1.0), sin modernizar su ortografía. En Torres Amat la petición de Is 63, 19b del *Leccionario* corresponde a Is 64, 1, y Is 64, 2b-7 se coteja con Is 64, 3b-8. Se conserva la dirección a Dios de Is 63, 16b.

| ID de variante | Autoridad y condición | Estado | Elementos afectados | Resolución |
| --- | --- | --- | --- | --- |
| `lecturas-b` | OLM (1981), n.º 2; USCCB, Calendario 2027 (ciclo dominical B) | required | `first-reading`, `psalm`, `second-reading`, `acclamation`, `gospel` | Dos lecturas, salmo responsorial del día, aclamación y Evangelio del ciclo B, sin mezclar ciclos ni lecturas feriales. |
| `salmo-estacional` | OLM (1981), *Praenotanda* n. 93 y nn. 173–174; IGMR n. 61 | permitted | `psalm` | Se estudia Sal 79 (80) propio del día; OLM permite sustituirlo en canto por un salmo común estacional de Adviento (Sal 24 [25] o Sal 84 [85]) y el texto cantado localmente puede diferir del publicado en la página de la USCCB. |
| `cantos` | IGMR nn. 48, 74, 87; *Graduale Romanum* / *Ordo Cantus Missae* | permitted | `entrance`, `offerings`, `communion` | Se estudian las antífonas propias del Misal (Sal 24 [25], 1-3 y Sal 84 [85], 13), distinguiéndolas del repertorio gregoriano del *Graduale* y sin presuponer un canto local de entrada, presentación de dones o Comunión. |
| `acto-penitencial` | IGMR n. 51 | permitted | Ritos iniciales | En domingo puede sustituirse el acto penitencial por la bendición y aspersión del agua en memoria del bautismo; no se presupone elección parroquial. |
| `gloria` | IGMR n. 53 | omitted | Ritos iniciales | Omitido en los domingos de Adviento. |
| `credo` | IGMR n. 68 | required | Liturgia de la Palabra | Profesión de fe dominical obligatoria; el Misal permite el Símbolo niceno-constantinopolitano o, especialmente en tiempos de penitencia o preparación, el Símbolo de los Apóstoles. |
| `prefacio-adviento` | *Missale Romanum* (2002), *Praefatio I de Adventu* (p. 311 del PDF); **IGMR / OGMR n. 365d** | required | `preface` | Rige el Prefacio I de Adviento (desde el I Domingo hasta el 16 de diciembre). Por **IGMR / OGMR n. 365d**, la Plegaria Eucarística IV queda excluida porque tiene prefacio invariable; el Prefacio I de Adviento se une a las Plegarias Eucarísticas I, II o III sin presuponer elección local. |
| `bendicion` | *Missale Romanum* (2002), *Benedictiones sollemnes* I.1 | permitted | `advent-blessing` | Bendición solemne de Adviento facultativa antes de la despedida; se explica sin presuponer su uso. |

Se estudia la Misa dominical sin ritos añadidos (sin presuponer rito parroquial de bendición de la corona de Adviento). Queda pendiente la colación directa del ejemplar impreso territorial del *Misal Romano* estadounidense en español y del *Leccionario* mexicano. No se reproduce ninguna traducción litúrgica protegida ni se propone traducción española propia de las oraciones vocales del Misal.
