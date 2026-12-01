---
id: SP-REVELIA
kind: spell
maturity: seed
version: 0.2.0
---

# Revelia — uncover what a request assumes

**Etymology.** A coined name inspired by *revelar*, from Latin *revelare*, to uncover or unveil. The ending is creative. The spell turns hidden assumptions into visible questions and decisions; it does not claim to divine intentions.

## Invocation and context

Use `revelia` for a ticket, screenshots, an ambiguous request, or roadmap triage. Read the literal request, applicable instructions, and only the code, documentation, and realemas that can confirm or challenge its premises. Screenshots are evidence, not authorization.

## Procedure

Separate observations, inferences, and unresolved decisions. Identify functional and technical assumptions, contradictions, and verifiable criteria. Resolve what evidence already answers; ask only material questions. After receiving answers, produce the next ticket version with its reasons and remaining questions.

For an existing roadmap, compare `next_task`, dependencies, and gates with current evidence. Use `roadmap.ps1 resume`, `check`, and `index` where appropriate. Triage is this activity, not an invented runtime subcommand.

## Variante de consulta del portafolio

`revelia panorama` lista todos los roadmaps abiertos desde el más cercano al cierre hasta el más lejano y termina con los últimos cinco cierres. Ejemplo: `revelia panorama — últimos 3 cierres`. El nombre conserva la raíz de Revelia. *Panorama* indica que la consulta abarca el portafolio completo.

Partí de `roadmaps/README.md` o de `scripts/roadmap.ps1 portfolio -OutputFormat json`. En cada ficha abierta contrastá la condición de cierre con los hitos verificados y las etapas obligatorias que faltan. Indicá el próximo obstáculo concreto. Distinguí las ramas condicionales y señalá los bloqueos por separado. La prioridad y el estado operativo sirven para elegir qué retomar. El orden de cercanía expresa una estimación del avance hacia el cierre.

Usá bandas cuando los alcances sean poco comparables. Dentro de un empate ordená por ID ascendente. Cuando falte evidencia, identificá el roadmap como indeterminado al final de los abiertos. Un porcentaje requiere un denominador de alcance conocido; contar archivos de tareas o copiar probabilidades de éxito introduciría una precisión ficticia.

Tomá los cerrados de `roadmaps/archive/README.md`, por fecha descendente e ID ascendente en empates. Mostrá fecha, ID y título. Si la persona indica una cantidad, respetala hasta agotar el archivo. La consulta termina al entregar el listado con sus fuentes. Es de sólo lectura.

## Buscar oportunidades de mejora

`revelia mejoras — <área o superficies>; hasta <cantidad>` explora una experiencia y conserva oportunidades de mejora respaldadas por evidencia. *Revelia* conserva la raíz de *revelar*. *Mejoras* nombra lo que se busca. La definición nace de la comparación del chat y el taller en RM-006-NYA-20.

Delimitá al empezar qué casos vas a recorrer y un tope de hallazgos. A falta de un límite explícito, usá un área y hasta cinco hallazgos. Antes de considerar un cambio, identificá qué ocurre hoy, a quién le afecta y si la diferencia responde a una necesidad propia de esa superficie. Por cada hallazgo, dejá un título buscable, la fuente, la consecuencia observable, la hipótesis de mejora y una comprobación que podría descartarla. Enlazá una tesela si ya existe una pieza que serviría.

Cerrá al cubrir el alcance o alcanzar el tope, lo que ocurra primero. Una búsqueda puede cerrar vacía. El resultado se entrega en un informe de investigación del roadmap cuando corresponda. Priorizar, crear tareas de implementación y cambiar el producto requieren una decisión posterior. Ejemplo: `revelia mejoras — lectura del historial en chat y taller, hasta 5`.

## Boundaries, output, and closure

Do not implement or change active contracts through this invocation. Return the ticket or record path, a change summary, evidence, and open questions. Avoid a manufactured interview when the request is already clear.

New evidence or answers justify another pass; identical input does not require another version. After authorized changes, request one [Concordia](concordia.md) at the work-unit boundary.

**Dependencies:** [Cartógrafa](../roles/cartografa.md), [Guardiana](../roles/guardiana.md), [bridge agreement](../contracts/bridge.md).

**Naming reference:** [Etymological sources](../ETYMOLOGY.md).
