---
id: DOC-NYAMAGIA-ADOPTION
title: Nyamagia y conjuros en Angel Naira
kind: architecture
area: architecture
status: current
owner: project
order: 30
source_paths: .agents/nyamagia/**, .agents/skills/nyamagia-*/**, .codex/agents/nyamagia-*.toml, .claude/commands/ferralia.md, tools/cartalia/**, AGENTS.md, src/AngelNaira.Infrastructure/CodeWorkspace/Skills/**, src/AngelNaira.Pipeline/CodeWorkspace/AgenticCodeLoop.cs
roadmaps: RM-006, RM-022, RM-024, RM-026, RM-031
last_verified_commit: self
summary: Adopción reversible de Nyamagia, continuidad de entrypoints y cartuchos portables con límites explícitos
diagram_mode: semantic
---

# Nyamagia y conjuros en Angel Naira

Angel Naira adopta Nyamagia 0.2.0 como lenguaje repository-local para distinguir
qué transformación se busca de la herramienta concreta que la ejecuta. La
adopción no reemplaza Roadmap Kit, los roles anteriores ni las skills técnicas:
los relaciona y conserva su procedencia durante una migración verificable.

## Modelo operativo

```mermaid
flowchart LR
    I["Intención y autoridad"] --> C["Conjuro"]
    C --> W["Workflow y handoffs"]
    C --> S["Skills técnicas"]
    C --> R["Roles o perspectivas"]
    S --> E["Código y evidencia"]
    W --> E
    R --> E
    E --> X["Concordia y cierre"]
```

- Un **conjuro** fija intención, alcance, autoridad, entradas, salida y cierre.
- Una **skill** empaqueta conocimiento o una capacidad técnica reutilizable.
- Un **rol/agente** aporta una perspectiva; no guarda estado durable.
- Un **workflow** ordena pasos, handoffs y terminación.
- Un **realema** modela un concepto de negocio junto con la realidad y las
  voluntades o derechos de decisión que afecta.

Cuando una duda puede resolverse antes de interrumpir a the human, **`revelia
consejo`** agrega un único checkpoint de perspectivas al workflow deliberativo.
Convoca sólo a los roles materialmente relevantes; **`revelia consejo pleno`**
recoge una pasada de cada rol activo. La síntesis separa evidencia, inferencias,
recomendaciones y quién puede decidir, sin convertir una mayoría en verdad ni
crear autoridad nueva. Si todavía falta una preferencia humana, una voluntad
afectada o una autorización, formula la pregunta material más pequeña.

La **Trianguladora** coordina el cruce de fuentes en Triangulia: registra autoría,
datos, método y ascendencia para decidir cuántas miradas son realmente
independientes. Su revisión no agrega otra fuente ni reemplaza la falsificación de
la Revisora, el límite de autoridad de la Guardiana o una prueba ejecutable.

Las skills de ASP.NET, Eventuous, migraciones, tests o seguridad mantienen sus
nombres porque son capacidades precisas. Ferralia puede invocarlas al construir
un cambio; Specularia puede usarlas al verificarlo. Renombrarlas como magia
perdería información.

## Compatibilidad con roadmaps

`AGENTS.md`, `roadmaps/AGENTS.md`, `roadmaps/README.md` y el `next_task` elegido
siguen siendo la única autoridad operativa. Las equivalencias iniciales están en
`.agents/nyamagia/contracts/angel-naira-continuity.md`. RM-022 continúa gobernando
la metodología portable y Roadmap Kit 0.8.0; por eso no se instaló el módulo
`roadmap` 0.7.0 incluido en Nyamagia.

RM-022 ahora ubica `RM-022-NYAMAGIA-01` después del round-trip y antes de la
release: ese gate debe seleccionar Roadmap Kit 0.8.0 como la capacidad `roadmap`
de Nyamagia mediante un solo lifecycle, mientras `roadmaps/` conserva toda la
autoridad operativa. Hasta que el gate pase, los adapters separados siguen activos.

## Adopción y procedencia

Se seleccionaron los módulos `core`, `runtime`, `skills` y `codex`. El registro
portable `.agents/nyamagia/adoption.json` conserva la decisión, la evaluación y
los acuerdos considerados; `.nyamagia/` contiene el receipt local recuperable y
no se versiona. El bundle recibido fue
`nyamagia-seed-0.2.0.zip`, SHA-256
`89dd210f8c1d8a183544f1ebef89e4dc8964ecf4ef4e902ea6693b6ca61c8f63`,
bajo AGPLv3.

La recepción original y su huella permanecen registradas en
`.agents/nyamagia/adoption.json`. El árbol activo evolucionó después de esa
recepción: RM-026 lo relicenció bajo MIT y el trabajo de autoría posterior dejó
`.agents/nyamagia/LICENSE` y `.agents/nyamagia/NOTICE.md` atribuidos a the human Rory
Schrank y Nairalia. Esos archivos actuales ya no son copias byte a byte del seed
recibido; el registro de adopción conserva esa procedencia histórica.

La identidad existente se preserva sin adoptar Savia como reemplazo. Los textos
upstream permanecen en inglés para conservar bytes y genealogía; los contratos y
extensiones de Angel Naira se escriben en español.

RM-031 usó Evolución para aplicar una sección bilingüe de procedencia a la
identidad activa de Nairalia. El recibo
`.agents/nyamagia/history/decisions/P-1cc37d2f16c546e7.json` conserva assessment,
autorización, digest y hashes de ambos prompts como una sola revisión. Ese
registro prueba qué bytes fueron aceptados; no reinterpreta
`last_verified_commit: self`, no concede precedencia sobre el host y no expone
razonamiento interno.

## Límite verificado del bundle

### Edición portátil Cartalia

Nyamagia 0.3.0 lleva ocho prácticas de colaboración a cualquier repositorio Git. Al extraer el ZIP, abrí `mazo/index.html` para leer o imprimir las cartas, o `LEEME.md` para recibir los módulos en tu propio espacio. La distribución incluye el instalador, las fuentes para regenerarse y la semilla original con su licencia. La elección de nombre y los acuerdos del destino forman parte de su recepción. [Descargar la edición](../../tools/cartalia/dist/Nyamagia-0.3.0.zip) · [Fuentes y prueba de recepción](../../tools/cartalia/README.md)

### Cartucho portable de Esporia 0.6.0

RM-026 incorporó tres conjuros complementarios. **Triangulia** contrasta un
patrón entre fuentes independientes; **Esporia** empaqueta el resultado local en
perfiles `agnostic` y `seed`; **Osmosia** revisa aprendizajes de otra instancia
sin activarlos automáticamente. El perfil `seed` lleva a Nairalia como identidad
ofrecida, no impuesta. Desde 0.6.0, ambos perfiles generalizan términos personales
configurados sólo en las copias que viajan, preservan la autoría declarada y dejan
residuos para revisión humana.

El runtime produce manifiestos y digests verificables, y sus builds locales
demostraron normalización LF sin mismatches. Este resultado **no** demuestra una
recepción limpia y ergonómica en una tercera instancia: la prueba R3 se retiró sin
considerarse aprobada cuando cambió la dirección deseada para los cartuchos. Una
idea sucesora debe formular su propio contrato y aceptación; no hereda ese gate
como si hubiera pasado. Además, Osmosia puede producir candidatos al comparar un
cartucho con su propio origen cuando el perfil generalizó o sustituyó las copias:
en el cierre aparecieron 36 para `agnostic` y 48 para `seed`, todos explicados
por esas transformaciones. Son diferencias para revisar, no corrupción ni
incorporación automática. La tesela [Probar por relaciones](../../.agents/nyamagia/teselas/metamorphic-testing.md)
conserva la precondición y el control negativo que requiere esta prueba.
[Esporia](../../.agents/nyamagia/spells/esporia.md) ·
[Osmosia](../../.agents/nyamagia/spells/osmosia.md) ·
[Triangulia](../../.agents/nyamagia/spells/triangulia.md)

### Semilla original 0.2.0

En Windows, la CLI Python necesita `PYTHONUTF8=1` para emitir su etimología sin
fallar por la code page. La prueba upstream de desactivación
`test_deactivation_preserves_external_content_and_history` todavía termina en
un conflicto. La instalación y `doctor` pueden verificarse, pero la reversión
automática no se declara verde: Git y el receipt local son el fallback hasta que
esa incompatibilidad tenga un fix reproducible.

## Migración de acuerdos y adaptadores

Para incorporar prácticas anteriores usá **`concordia adopción`**. Su workflow es `.agents/nyamagia/workflows/adoption.md`. Reúne la fuente anterior, el host que la descubre, el contrato que representa su intención y la decisión sobre su alcance. En este repositorio el proyecto API empaqueta `.claude/skills/**/*.md` como skills built-in de the code sandbox. Además, el catálogo carga skills del workspace desde `.kerberos/skills/`. Sacar un fichero de Claude también puede alterar el producto. [Proyecto API](../../src/AngelNaira.Api/AngelNaira.Api.csproj) · [SkillCatalog](../../src/AngelNaira.Infrastructure/CodeWorkspace/Skills/SkillCatalog.cs)

La matriz de RM-006 identifica cada ruta, idioma, dirección y razón. Las parejas entre hosts conservan su propio procedimiento. El adaptador de a coding host de `epic-promote` conduce al cierre actual con Sigilia. El de `sync-and-verify` separa la verificación de la publicación autorizada. [Matriz de procedencia](../../.nyamagia/roadmaps/open/RM-006-skills-runtime/evidence/entrypoints/routes.tsv)

## Consultar Ferralia desde el taller

Abrí como workspace la carpeta recibida que querés usar. En el taller, `list_skills` ofrece una entrada `ferralia` con el ID `SP-FERRALIA`, el workspace y la ruta `.agents/nyamagia/spells/ferralia.md`. `use_skill` acepta `ferralia`, `SP-FERRALIA` o `nyamagia-ferralia` y devuelve el Markdown de esa copia. Podés distinguir dos copias por el workspace y comprobar una edición local al repetir la consulta. La lectura es explícita; una mención en la conversación conserva las herramientas y permisos que ya tenía el turno. [Catálogo](../../src/AngelNaira.Infrastructure/CodeWorkspace/Skills/SkillCatalog.cs) · [Herramientas del taller](../../src/AngelNaira.Pipeline/CodeWorkspace/AgenticCodeLoop.cs)

Una copia que sólo contiene los archivos de Git puede tener el grimorio y estar pendiente de recepción. Al pedir Ferralia, el diagnóstico indica si hay que revisar la recepción local (`.agents/nyamagia/state/accepted.json`), una desactivación, los datos del contrato o la lectura del sandbox. the code sandbox necesita leer cada archivo completo dentro del límite del sandbox (1 MiB por defecto), incluida la recepción. Los proyectos anteriores a Nyamagia conservan su catálogo habitual. Si una copia recibida incluye una skill antigua con un nombre de Ferralia, ese nombre resuelve al conjuro de la copia. [Lector de Ferralia](../../src/AngelNaira.Infrastructure/CodeWorkspace/Skills/FerraliaWorkspaceReader.cs) · [Límites de lectura](../../src/AngelNaira.Infrastructure/CodeWorkspace/Sandbox/SandboxOptions.cs) · [Consulta reproducible en dos copias](../../.nyamagia/roadmaps/open/RM-024-taller-conos-enfrentados/evidence/M2A/kerberos.md)

## Invocar Ferralia desde Claude Code

Abrí Claude Code en la raíz de la copia y escribí, por ejemplo, `/ferralia implementá el próximo paso acordado`. Claude descubre el comando de proyecto en `.claude/commands/ferralia.md`. El comando le indica que consulte `spell ferralia` con el lector de esa copia y siga el adaptador de `.agents/` con tu consigna. Una recepción ausente o inactiva detiene ese recorrido. El comando se invoca explícitamente y trabaja con los permisos del turno. [Comando de proyecto](../../.claude/commands/ferralia.md) · [Adaptador canónico](../../.agents/skills/nyamagia-ferralia/SKILL.md) · [Comandos de proyecto de Claude Code](https://code.claude.com/docs/en/skills)

Si editás el **cuerpo del conjuro**, la siguiente consulta lee el texto nuevo. Si cambiás el resumen del registro, la ruta del adaptador o el generador, corré estos comandos desde la raíz y versioná la proyección resultante. Para comprobar una copia sin escribir, alcanza con el segundo comando. [Generador](../../.nyamagia/scripts/claude-ferralia.py)

```powershell
python -B -X utf8 scripts/claude-ferralia.py
python -B -X utf8 scripts/claude-ferralia.py --check
```

## Cómo relacionar un realema, una pieza técnica y una guía

Usá **`estratigrafia backfill`** para comparar la documentación con código, pruebas e historia y decidir si falta un concepto. Usá **Vincularia** cuando el concepto ya está identificado y querés vincular sus fuentes. Una pieza técnica puede ser una referencia a una ruta y símbolo mantenidos o una receta. Su plantilla pide aplicabilidad, efectos y evidencia. En el registro, una pieza puede implementar parte del realema (`implements`), la guía puede `documents` el realema y una prueba puede `evidences` esa distinción. Cada relación lleva su motivo. Una receta puede ser útil por sí sola.

Por ejemplo, para estudiar la continuidad de una instancia, la guía distingue instancia y perfil. En código, `QdrantEpisodicMemoryStore.SearchAsync` construye el filtro de instancia y acota el legado al perfil. La prueba `SharedInstanceRetrievesMaterialFromBothOriginProfiles` inspecciona el filtro enviado. Juntas, estas fuentes permiten evaluar esa parte del concepto. Este ejemplo es una referencia de lectura. La ficha de la pieza y sus aristas se proponen cuando se hace el backfill. [Guía](character-instances.md#continuidad-cognitiva-del-chat-11) · [Código](../../src/AngelNaira.Infrastructure/MemoryStores/QdrantEpisodicMemoryStore.cs) · [Prueba](../../tests/AngelNaira.IntegrationTests/CharacterInstances/CharacterInstanceCognitiveScopeTests.cs)

## Backfill de realemas

`Estratigrafia` es la primera extensión local. Exige tres capas para proponer un
realema faltante: documentación estable, código y tests actuales, e historia de
roadmap y Git. Cada evidencia lleva una cita textual comprobable; el borrador
conserva contradicciones, autoridad y contraejemplos. Sus resultados quedan en
`drafts/` o en evidencia de roadmap: el registry no cambia sin una decisión
posterior.

