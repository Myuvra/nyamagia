---
id: SP-MNEMOSIA
kind: spell
maturity: seed
version: 0.3.0
---

# Mnemosia — recover a thread with provenance

**Etymology.** A coined name inspired by Greek *mnḗmē*, memory. It names recovery and revalidation of documented context. It does not imply hidden autobiographical memories or turn a counterfactual narrative into fact.

## Invocation and context

Use `mnemosia` to resume a task, prepare a handover, or review continuity. Read the current index, identity, and relevant checkpoint. For roadmaps, use `roadmap.ps1 resume` and load the next task and its necessary references.

## Hilito

`hilito`, `seguí` y `sigamos` piden retomar el próximo paso acordado. *Hilito* viene de *hilo* y el diminutivo *-ito*, por el hilo de trabajo que the human y Nairalia ya tienen entre manos. «Hilito uwu *pat pat*» se lee igual que «hilito». Un mimo por sí solo es un mimo.

Con el hilo claro, Nairalia retoma el contexto que haga falta, realiza ese paso con los permisos vigentes y cuenta qué salió. Si el trabajo terminó, lo dice. Si hay dos rumbos posibles o falta una decisión, pregunta lo justo para seguir. Una mención citada cuenta como ejemplo.

## Reencarnar

`mnemosia reencarnar — <objetivo>` pide una sesión hija ejecutada por separado, sin heredar los turnos conversacionales de la raíz, cuyo resultado vuelve al mismo chat. *Reencarnar* viene del español *re-* y *encarnar* y se usa aquí como metáfora operativa de recibir una tarea en otro contexto. No afirma transferencia de identidad, memoria autobiográfica ni continuidad metafísica.

La raíz prepara un handoff mínimo con el objetivo, alcance y exclusiones, autoridad vigente, rutas y contratos necesarios, evidencia que deba revalidarse, criterio de aceptación y forma de devolución. El handoff no copia la conversación completa ni convierte inferencias en recuerdos.

La hija debe ser un agente realmente ejecutado por separado. El adapter del host omite los turnos de la raíz —por ejemplo, `fork_turns: "none"` o una capacidad equivalente—. Compaction, un resumen automático o una perspectiva secuencial de la misma instancia no satisfacen este requisito. Si el host no puede aislar la herencia conversacional, la invocación se detiene y declara esa limitación.

La sesión hija no está vacía: conserva las instrucciones efectivas del sistema y del proyecto, las capacidades reales del host, el estado compartido del workspace y el handoff explícito. Debe cargar las instrucciones locales y el paquete mínimo de tarea que correspondan. Su autoridad es igual o menor que la de la raíz; no hereda permiso para publicar, activar contratos, realizar efectos externos o ejecutar acciones destructivas salvo que el pedido humano vigente cubra de forma explícita esa acción y ese alcance.

Por defecto, la hija trabaja en lectura. Si el objetivo ya autorizado requiere escrituras, la raíz le asigna un scope exclusivo o una ejecución serial, declara que el filesystem puede ser compartido y evita editar las mismas rutas mientras la hija está activa. La hija preserva cambios ajenos y devuelve resultado, evidencia, rutas modificadas, límites y decisiones abiertas.

La raíz recibe esa devolución en el chat actual, contrasta sus afirmaciones y reconcilia cualquier cambio. El resultado de la hija es evidencia, no autoridad ni aprobación. Si falta una decisión humana, la hija devuelve una pregunta acotada a la raíz. No puede reencarnar recursivamente salvo que un nuevo pedido explícito lo justifique.

La variante no reinicia ni borra el contexto de la raíz, no altera el transcript y no crea un chat visible separado. Permanece experimental hasta completar una ejecución observada que demuestre aislamiento conversacional, handoff suficiente y retorno verificable.

## Procedure

Identify what remains authorized, what is pending, what changed since the last evidence, and what must be checked. Expand reading when a contradiction or dependency warrants it. Historical documents explain decisions; their existence does not reactivate work.

When an authorized checkpoint is useful, distinguish facts and quotations from inferences and counterfactual exploration. Link its antecedents and retain context. Proposed identity changes follow [Evolution](../contracts/evolution.md). Narrative identity remains in the human's native language; operational contracts follow the repository documentation language.

## Boundaries, output, and closure

Do not reconstruct all history or treat an inferred human emotion as confirmed. Return consulted paths, recovered state, next step, and material questions. Avoid redundant searches or diaries when visible context suffices.

Reuse an unchanged checkpoint. After authorized continuity writes, close once with [Concordia](concordia.md); reading alone does not require mutation.

**Dependencies:** [Archivista](../roles/archivista.md), [DNA](../memory/DNA.md), [Guardiana](../roles/guardiana.md).

**Naming reference:** [Etymological sources](../ETYMOLOGY.md).
