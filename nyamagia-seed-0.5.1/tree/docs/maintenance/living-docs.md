---
id: DOC-MAINT-LIVING-DOCS
title: Living Docs
kind: reference
area: maintenance
status: current
owner: project
order: 10
source_paths: scripts/docs.ps1, scripts/test-docs.ps1, docs/.legacy-baseline.txt
roadmaps: RM-013, RM-021
last_verified_commit: self
summary: Schema, índices, grafos estructurales, impacto y drift documental reproducibles
diagram_mode: none
---

# Living Docs

Angel Naira separa el estado operativo del trabajo y la documentación estable:

- `roadmaps/` gobierna prioridad, gates y próximas tareas;
- `docs/` explica comportamiento implementado, operación y decisiones aceptadas;
- Git conserva la historia;
- `docs/_generated/` y la región generada de este índice son vistas, no otra fuente de verdad.

## Comandos disponibles

```powershell
pwsh -NoProfile -File scripts/docs.ps1 check
pwsh -NoProfile -File scripts/docs.ps1 check -Strict
pwsh -NoProfile -File scripts/docs.ps1 check -Format json
pwsh -NoProfile -File scripts/docs.ps1 index
pwsh -NoProfile -File scripts/docs.ps1 graph
pwsh -NoProfile -File scripts/docs.ps1 affected -Base HEAD~1 -Head WORKTREE
pwsh -NoProfile -File scripts/docs.ps1 drift -Head WORKTREE
pwsh -NoProfile -File scripts/docs.ps1 promote -Roadmap RM-### -Task RM-###-T##
pwsh -NoProfile -File scripts/docs.ps1 promote -Roadmap RM-### -Task RM-###-T## -Apply
pwsh -NoProfile -File scripts/docs.ps1 migrate -Document docs/area/legacy.md `
  -DocumentId DOC-AREA-NOMBRE -DocumentTitle "Título revisado" `
  -Kind reference -Area area -DocumentStatus current -Owner project `
  -SourcePaths "src/Area/**" -Roadmaps RM-### -DiagramMode none
pwsh -NoProfile -File scripts/docs.ps1 migrate -Manifest docs-migration.json
pwsh -NoProfile -File scripts/docs.ps1 migrate -Manifest docs-migration.json -Apply
pwsh -NoProfile -File scripts/roadmap.ps1 close-check -Roadmap RM-###
pwsh -NoProfile -File scripts/test-docs.ps1
```

`check` valida el frontmatter plano, IDs únicos, tipos/estados, ownership, fuentes confinadas al repo, commits declarados, ciclos de supersession y links locales de los documentos administrados. El parser de links reconoce paréntesis balanceados. Los documentos históricos administrados reportan links rotos como advertencia; los documentos `current` los tratan como error. `-Strict` comprueba además que las vistas generadas coincidan byte a byte con la metadata actual.

`index` sólo corre sobre metadata válida. Reemplaza la región delimitada de `docs/README.md` y regenera `docs/_generated/catalog.md` con orden `area → order → title → id`. Escribir dos veces sobre el mismo árbol deja los mismos bytes.

`graph` regenera `docs/_generated/structure.md`: áreas→documentos, roadmaps de procedencia y supersession declarada. Los IDs Mermaid derivan de IDs canónicos y los links apuntan al Markdown authored. No examina nombres de clases ni inventa secuencias, estados o arquitectura de runtime.

`affected` compara dos puntos Git y explica cada intersección `path → source_glob → document_id`. `WORKTREE` incluye cambios staged, unstaged y archivos nuevos no ignorados. El reporte conserva las marcas whitespace/ignored para auditoría, aunque no las convierte en drift relevante.

`drift` evalúa cada documento `current` como `fresh`, `attention` o `unknown` sin escribir esa salud en el frontmatter. Un cambio relevante bajo `source_paths` produce `attention`; whitespace-only y paths cubiertos por `drift_ignore` no. `last_verified_commit: self` resuelve el último commit del documento; si el documento se actualiza en el mismo working tree, esa revisión local se considera la nueva línea de base pendiente de commit.

`promote` lee el `docs_impact` de una tarea y, por defecto, sólo presenta el plan. `-Apply` puede crear un target declarado en `docs_targets` como scaffold con `promotion_state: scaffold`; repetirlo es no-op, pero cualquier edición inesperada produce conflicto y nunca se sobrescribe. `update`, `verify` y `supersede` siempre requieren revisión authored.

`migrate` incorpora Markdown existente del baseline al contrato administrado. Por defecto sólo devuelve el plan; exige que ID, título, tipo, área, estado, owner, fuentes, procedencia y modo de diagrama sean explícitos. `-Apply` antepone el frontmatter sin cambiar un byte del cuerpo previo, retira el path del baseline y regenera README, catálogo y grafo. Documento, baseline y vistas se restauran a sus bytes anteriores si la validación final falla. El comando no decide vigencia ni reescribe la prosa.

El modo individual recibe la metadata por parámetros. Para lotes se usa un manifiesto relativo al repositorio con schema estricto y versionado:

```json
{
  "schema": "roadmap-kit.docs-migration/v1",
  "documents": [
    {
      "document": "docs/area/legacy.md",
      "documentId": "DOC-AREA-NOMBRE",
      "documentTitle": "Título revisado",
      "kind": "reference",
      "area": "area",
      "documentStatus": "current",
      "owner": "project",
      "sourcePaths": "src/Area/**",
      "roadmaps": "RM-###",
      "diagramMode": "none"
    }
  ]
}
```

Las propiedades opcionales son `sourceReason`, `summary`, `documentOrder` y `supersedes`. Una versión desconocida, una propiedad ausente/desconocida o IDs/paths duplicados bloquean el lote antes de escribir. El plan conserva el orden del manifiesto e incluye el SHA-256 de cada cuerpo. Con `-Apply`, todos los documentos se aceptan juntos o se restauran juntos; el modo individual conserva el mismo contrato.

`roadmap close-check` agrega los impactos de tareas `done`, valida el `CLOSEOUT.md`, exige que `documentation` liste cada destino estable y comprueba index/graph vigentes. Un scaffold no revisado, procedencia `roadmaps` ausente o impacto incumplido bloquea el archivo sin mover nada.

`-Format json` ofrece una salida estable para automatización. Los exit codes son `0` para éxito, `1` para incumplimientos accionables —incluidos `attention`/`unknown` de drift— y `2` para fallos internos. Referencias o parámetros inválidos son errores de input y devuelven `1`.

## Schema administrado

Todo documento nuevo —excepto el shell especial `docs/README.md`— declara:

```yaml
---
id: DOC-AREA-NOMBRE
title: Título humano
kind: architecture
area: area
status: current
owner: project
source_paths: src/Area/**
last_verified_commit: self
---
```

Tipos válidos: `architecture`, `reference`, `how-to`, `runbook`, `decision`, `generated`, `archive`. Estados persistidos: `current`, `superseded`, `archived`. Prioridades, tareas y estados `planned/doing` no pertenecen a `docs/`.

`diagram_mode: semantic` identifica diagramas authored cuya lectura afirma arquitectura, secuencias o estados del producto. Exige `owner`, `source_paths` verificables —no `none`— y al menos un bloque `mermaid` con fence compatible de apertura/cierre. El checker valida ese contrato mecánico, no intenta decidir si la semántica del diagrama es verdadera: esa responsabilidad continúa en la revisión authored y sus fuentes.

Los documentos `kind: generated` declaran siempre `diagram_mode: structural`. Pueden contener una vista Mermaid derivada de metadata, como el mapa estructural, o sólo tablas derivadas, como el catálogo; nunca se les exige ni se les permite presentar semántica inferida como si fuera authored.

Un documento `current` declara `source_paths` y `last_verified_commit`; si no tiene una fuente mecánica útil usa `source_paths: none` junto a `source_reason`. `self` significa el último commit que modificó ese documento y permite verificar código y prosa en el mismo cambio sin intentar escribir el hash del propio commit.

Las tareas nuevas declaran `docs_impact`: `create:ID`, `update:ID`, `verify:ID`, `supersede:OLD->NEW` o `none`. `none` exige una razón fuera de research; `create` exige un mapping `docs_targets: ID=docs/area/archivo.md`. El cumplimiento se deriva del documento y del closeout, no de un checkbox duplicado.

## Migración incremental

[`../.legacy-baseline.txt`](../.legacy-baseline.txt) contiene únicamente los paths sin frontmatter que existían al adoptar el sistema. Esos documentos siguen visibles bajo “Legado pendiente de migración”. Un Markdown nuevo sin metadata falla: el conjunto legacy puede reducirse, nunca crecer por accidente.

Para migrar uno o varios documentos, primero ejecutar `migrate` sin `-Apply`, conservar el plan como evidencia y revisarlo. Si `source_paths: none`, también es obligatorio declarar `sourceReason`/`-SourceReason`; `roadmaps: none` expresa explícitamente que no existe procedencia de roadmap. Al aplicar, la metadata y la salida de los generadores se aceptan juntas o se revierten juntas. No hace falta reescribir la prosa ni migrar todo `docs/` para entregar un corte pequeño.

## Regiones generadas

No editar entre `<!-- docs:index:start -->` y `<!-- docs:index:end -->`, ni editar a mano `docs/_generated/catalog.md` o `docs/_generated/structure.md`. Los generadores preservan contenido authored y sólo escriben archivos cuando cambian bytes.

`roadmap.ps1 index` también trata `roadmaps/README.md` como vista reparable: valida metadata y todos los demás links, regenera el índice y después ejecuta el check completo. Ese orden permite retirar el enlace de un roadmap recién archivado sin aceptar otros enlaces rotos.

Los diagramas Mermaid de arquitectura o runtime continúan authored y revisados. El grafo generado sólo representa metadata explícita. La promoción y el close-check preparan/revisan documentación, pero el movimiento final a `roadmaps/archive/` continúa siendo una acción explícita del workflow.

