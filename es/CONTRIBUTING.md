# Cómo contribuir {#how-to-contribute}

No hace falta saber Git, editar archivos fuente ni reescribir un párrafo. Una contribución útil puede ser una sola oración.

Un comentario da inicio a una investigación; cada cambio propuesto se sigue comprobando con las fuentes que rigen y con las normas editoriales.

## Lo más fácil: envíen una nota breve {#easiest-send-a-short-note}

Abran un *issue* en [github.com/spincyc/triptych/issues](https://github.com/spincyc/triptych/issues) o escriban a <71109625+spincyc@users.noreply.github.com>. Si alguien les dio un PDF, también sirve devolverle a esa persona su nota. El equipo puede convertir un comentario ordinario en una instrucción —una petición en lenguaje sencillo— para un agente de IA.

Las notas útiles pueden ser breves:

- «El tratamiento de esta doctrina parece ambiguo. Compruébenlo con las fuentes magisteriales citadas».
- «Esta sección parece confundir doctrina, disciplina y opinión teológica. Revísenla».
- «Un sacerdote debería poder encontrar más rápido la respuesta pastoral. Conserven las fuentes, pero aclaren la estructura».
- «Al documento le falta una objeción o una autoridad importante. Investíguenla en todo el texto, no solo aquí».

Si pueden, indiquen el documento y la página o sección, pero basta con una observación general. Revisen el cambio propuesto y envíen otra nota; varias rondas breves pueden mejorar mucho un documento.

## Más avanzado: ejecuten ustedes mismos un agente {#more-advanced-run-an-agent-yourself}

Git guarda los archivos y el historial del proyecto. Un agente de programación con IA puede editarlos, comprobarlos y reconstruirlos.

1. Clonen el repositorio con la dirección que muestra su sitio de alojamiento. Si ya tienen una copia, actualícenla y comiencen desde una rama `main` limpia.
   `git clone --single-branch --filter=blob:none <repository-url>` conserva el historial de la rama y
   aplaza el contenido histórico de los archivos hasta que Git lo necesite. Una copia normal
   descarga igualmente el árbol de fuentes actual. No usen `--depth`: las fechas de
   revisión de las ediciones necesitan el historial completo y rechazan una copia superficial.
   Retirar los PDF del árbol actual no reduce el historial conservado ni una copia
   ya existente. Si un espacio de trabajo asigna una rama, mantengan esa rama y sigan sus
   instrucciones locales.
2. Desde la carpeta principal del repositorio, inicien Codex directamente. La copia actual es el espacio de trabajo ordinario; no creen, muevan, borren ni administren *worktrees* por su cuenta.
   La lectura ordinaria en la terminal usa el índice ligero versionado y carga a petición
   los registros canónicos seleccionados; no construye antes el sitio completo.
   [Configuración y rendimiento del lector](../docs/reader-performance.md) explica la configuración,
   el mantenimiento del índice y las comprobaciones completas, que son aparte.
   Los datos de lectura del navegador se generan fuera de Git a partir de las fuentes
   canónicas. En un espacio de trabajo, definan
   `TRIPTYCH_BROWSER_DATA_ROOT=.scratch/browser-data`; la construcción
   verifica las salidas exactas almacenadas en caché o reconstruye sin conexión una caché ausente. No
   confirmen en Git los datos de lectura generados ni editen una caché sellada. El índice ligero
   versionado se mantiene aparte. Vean
   [Datos web](../guidance/web-data.md) para el trabajo aislado con productores y las actualizaciones
   explícitas del descriptor después de un cambio intencional en las fuentes.
3. Denle al agente una petición ordinaria, con las fuentes, preocupaciones, énfasis o límites que importen.
   El agente debe leer primero `PROJECT-WORK.md` y
   `promised-deliverables.toml`, registrar allí cualquier resultado nuevo prometido y
   conciliar ambos registros antes de informar que terminó.
4. Revisen los cambios y los resultados de la verificación. Las sesiones directas de Codex tienen
   autorización permanente para hacer *commits* ordinarios coherentes y enviar con regularidad
   puntos de control validados a `origin/main` cuando trabajan con ese flujo
   ordinario. Una rama asignada del espacio de trabajo o una instrucción de tarea más limitada rige
   en su lugar; no la cambien a `main`.
5. Lean la fuente revisada o la edición de lectura, además de la vista línea por línea
   de lo que cambió. Las secciones canónicas y los estilos compartidos son las entradas; un PDF
   solo se genera cuando se solicita una edición. Los cambios de estilo o de estructura
   no exigen reconstruir ni publicar una colección de PDF. Vean
   Previsto · [Impresión](../docs/printing.md).
6. Antes de cada envío (*push*), el agente debe examinar el rango exacto de envíos salientes,
   confirmar que cada objeto que se vuelve accesible está destinado a hacerse público y
   ejecutar las comprobaciones que exige la guía afectada. Enviar a `origin/main`
   pone en marcha el flujo de GitHub Pages y autoriza ese intento automático de
   despliegue; no autoriza forzar envíos, reescribir el historial, cambiar
   remotos ni desplegar en otro lugar.
7. Continúen con otra unidad de trabajo coherente en lugar de acumular una rama de sesión
   grande sin enviar.

Una buena instrucción inicial es esta (los agentes trabajan con la guía del proyecto en inglés):

```text
Read AGENTS.md and the applicable guidance completely. Revise [document] to [describe the concern or desired result]. Check the governing sources, preserve material uncertainty, update the publication manifest and research records, and validate the affected source and reader editions. Follow the assigned branch and task authority for commits and publication.
```

El agente debe hacer el trabajo técnico. Quien contribuye sigue siendo responsable de juzgar si el resultado es fiel, claro y digno de proponerse.

### Cómo contribuir con investigación reutilizable {#contributing-reusable-research}

Cuando varias publicaciones usan la misma obra externa, identifiquen la obra,
la edición, el artefacto exacto y el lugar comprobado una sola vez en `src/sources/` y den
a cada publicación su propio `research/source-bindings.toml`. Cuando la obra pertinente
es una parte delimitada de una antología o de otro contenedor con propietario propio,
registren un segmento en la edición de esa parte y apúntenlo al
único artefacto exacto del contenedor; no dupliquen ni reasignen falsamente los
bytes del contenedor. Reutilicen la identidad y la evidencia canónicas; no copien en las demás
publicaciones la interpretación ni el juicio de suficiencia de quien la usa. Registren la vía
de obtención, el *hash* del artefacto cuando se obtuvieron los bytes
y la base de derechos de todo lo que se proponga versionar. Puede conservarse una fuente
completa con búsqueda o un segmento delimitado con búsqueda cuando es
lícito y de tamaño razonable, pero poseerlo o buscar en él no significa que
se haya examinado o verificado cada pasaje.

Después de cambiar una publicación o un registro de fuente, actualicen el inventario estructural
de fuentes, revisen cualquier clasificación nueva o presencia de familias de fuentes, actualicen
el registro de familias y ejecuten `make check-sources`. El orden detallado y la
auditoría aparte de revisión de familias están en
[`guidance/sources.md`](../guidance/sources.md).

## Lo más elaborado: prueben otros objetivos de base {#most-sophisticated-test-different-base-objectives}

Una rama de Git es una línea de trabajo separada. Permite cambiar los objetivos editoriales de fondo del proyecto sin alterar la biblioteca principal.

Creen una rama experimental, por ejemplo:

```sh
git switch -c experiment/my-objectives
```

Después revisen los archivos pertinentes en `guidance/`: tal vez la norma universal de evidencia, un perfil de género, el público, la jerarquía de fuentes o el límite entre la síntesis basada en fuentes y la exploración editorial. Expongan con claridad los objetivos alternativos, encomienden la misma tarea a un agente y comparen los resultados.

Esto pone a prueba el método editorial, no la verdad ni la autoridad de la enseñanza católica. Mantengan el experimento aparte hasta que se hayan revisado sus fuentes, métodos y consecuencias; una prosa persuasiva no convierte una rama alternativa en la biblioteca vigente.

## Licencias de las contribuciones {#licensing-contributions}

Al enviar intencionalmente texto, código u otro material para que se incluya, aceptan licenciarlo bajo los términos que se aplican a esa parte del repositorio: CC BY 4.0 para el contenido creado por el proyecto y MIT para el software y las herramientas de composición tipográfica reutilizables indicadas. Conservan los derechos de autor o derechos semejantes que tengan; no se transfiere la propiedad.

Envíen solo material que hayan creado o que estén autorizados a aportar. Identifiquen las citas, traducciones, imágenes y demás material de terceros junto con su fuente y su situación de derechos. Un comentario ordinario no queda licenciado por el solo hecho de motivar una revisión. Vean Previsto · [Licencias](../LICENSE) y Previsto · [Material de terceros](../THIRD_PARTY.md); estos textos legales se publican en inglés, y el texto en inglés es el que rige.

## Puntos de partida técnicos {#technical-starting-points}

- [Instrucciones del repositorio](../AGENTS.md)
- [Registro permanente del trabajo del proyecto](../PROJECT-WORK.md)
- [Contrato de resultados prometidos](../guidance/promised-deliverables.md)
- [Norma editorial y de evidencia](../guidance/editorial.md)
- [Contrato del repositorio y de las publicaciones](../guidance/repository.md)
- [Esquemas de las publicaciones](../guidance/document-schemas.md)
- Previsto · [Impresión de una edición](../docs/printing.md)
- [Configuración y rendimiento del lector](../docs/reader-performance.md)
- [Contrato de la biblioteca de fuentes reutilizables](../guidance/sources.md)
- [Biblioteca de fuentes reutilizables](../src/sources/README.md)
- [Acerca de](ABOUT.md)

`AGENTS.md` dirige cada tipo de documento a su perfil detallado. Estos documentos técnicos están en inglés.
